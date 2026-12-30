# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zustand._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zustand import _values as _storage
_linked_fn____npm_cache_packages_087394cbb9aede56c3_31fbca379b = False
def fn____npm_cache_packages_087394cbb9aede56c3_31fbca379b(state, local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, local_t2p_l53_5fc9cb59f5_2, local_t2p_l54_0591951947_3, local_t2p_l55_88de113ff7_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_31fbca379b"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_31fbca379b, unit_5e223c5a54fc, unit_de618a50001c
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_31fbca379b:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_c as unit_5e223c5a54fc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_31fbca379b = True
    with state._heap.frame(state, (local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, local_t2p_l53_5fc9cb59f5_2, local_t2p_l54_0591951947_3, local_t2p_l55_88de113ff7_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l51_495981ac44_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l55_88de113ff7_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l52_4223434bf1_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l53_5fc9cb59f5_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l55_88de113ff7_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArgsFrom_102063____f77b86cb42(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_5e223c5a54fc.fn____npm_cache_packages_087394cbb9aede56c3_0f26ecc2d1(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_303bf67d99 = False
def fn____npm_cache_packages_087394cbb9aede56c3_303bf67d99(state, local_t2p_l383_c3ad26a57c_0, local_t2p_l384_0b8bfe78f7_1, local_t2p_l385_56d5c46ce1_2, local_t2p_l386_24bcf44e94_3, local_t2p_l387_4172b1a838_4, local_t2p_l388_6f31287587_5, local_t2p_l389_3da7494dc8_6, local_t2p_l390_a7b6cdc305_7, local_t2p_l391_0a6d4143c5_8, local_t2p_l392_0156687b58_9, local_t2p_l393_684f42a4bb_10):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_303bf67d99"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_303bf67d99, unit_232313f05355, unit_2f2b66fd17c0, unit_4d89f1d7a209, unit_51fda80c043a, unit_8b118f05f99e, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_cd8f1bf3f4c0, unit_d6ab9f6c6ccb, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_303bf67d99:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_b as unit_2f2b66fd17c0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_5 as unit_8b118f05f99e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zustand.units.esm import middleware_67fc01ce6f as unit_cd8f1bf3f4c0
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_0 as unit_d6ab9f6c6ccb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_303bf67d99 = True
    with state._heap.frame(state, (local_t2p_l383_c3ad26a57c_0, local_t2p_l384_0b8bfe78f7_1, local_t2p_l385_56d5c46ce1_2, local_t2p_l386_24bcf44e94_3, local_t2p_l387_4172b1a838_4, local_t2p_l388_6f31287587_5, local_t2p_l389_3da7494dc8_6, local_t2p_l390_a7b6cdc305_7, local_t2p_l391_0a6d4143c5_8, local_t2p_l392_0156687b58_9, local_t2p_l393_684f42a4bb_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = _Cell("_a")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l394_ee865972b1_14 = _roots.bind(_Cell(value_14))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l394_ee865972b1_14.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_19)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_21 = local_t2p_l393_684f42a4bb_10.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("type")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l395_a63f6b0a08_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l395_a63f6b0a08_24)
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l396_9ca710b6bd_25 = 2
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_27 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_29 = local_t2p_l396_9ca710b6bd_25
                                    value_30 = value_29 == 2
                                    value_31 = value_30
                                    if value_30:
                                        value_32 = local_t2p_l395_a63f6b0a08_24
                                        value_33 = "ACTION"
                                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = _storage._equal_e18b50ad06c684(value_32, value_34)
                                        value_31 = value_35
                                    if value_31:
                                        def value_36():
                                            nonlocal local_t2p_l396_9ca710b6bd_25
                                            try:
                                                local_t2p_l396_9ca710b6bd_25 = 0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_36()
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
                                    value_37 = local_t2p_l396_9ca710b6bd_25
                                    value_38 = value_37 == 2
                                    value_39 = value_38
                                    if value_38:
                                        value_40 = local_t2p_l395_a63f6b0a08_24
                                        value_41 = "DISPATCH"
                                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _storage._equal_e18b50ad06c684(value_40, value_42)
                                        value_39 = value_43
                                    if value_39:
                                        def value_44():
                                            nonlocal local_t2p_l396_9ca710b6bd_25
                                            try:
                                                local_t2p_l396_9ca710b6bd_25 = 1
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_44()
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
                                    value_45 = local_t2p_l396_9ca710b6bd_25
                                    value_46 = value_45 <= 0
                                    if value_46:
                                        def value_47():
                                            nonlocal local_t2p_l396_9ca710b6bd_25
                                            with _roots.heap.statement_context:
                                                value_48 = local_t2p_l393_684f42a4bb_10.get()
                                                _stmt_stack[-1].append(value_48)
                                                value_49 = _Cell(value_48)
                                                _stmt_stack[-1].append(value_49)
                                                value_50 = _Cell("payload")
                                                _stmt_stack[-1].append(value_50)
                                                value_51 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_49, value_50)
                                                _stmt_stack[-1].append(value_51)
                                                value_52 = _Cell(value_51)
                                                _stmt_stack[-1].append(value_52)
                                                value_53 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_52)
                                                value_54 = value_53
                                                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
                                                _stmt_stack[-1].append(value_55)
                                                value_56 = _Cell(value_55)
                                                _stmt_stack[-1].append(value_56)
                                                value_57 = "string"
                                                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
                                                _stmt_stack[-1].append(value_58)
                                                value_59 = _Cell(value_58)
                                                _stmt_stack[-1].append(value_59)
                                                value_60 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_56, value_59)
                                                value_61 = not (value_60)
                                                value_62 = value_61
                                                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_62,))
                                                _stmt_stack[-1].append(value_63)
                                                value_64 = _Cell(value_63)
                                                _stmt_stack[-1].append(value_64)
                                                value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_64)
                                                if value_65:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_66 = _Cell("console")
                                                                _stmt_stack[-1].append(value_66)
                                                                value_67 = _Cell(True)
                                                                _stmt_stack[-1].append(value_67)
                                                                value_68 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_66, value_67)
                                                                _stmt_stack[-1].append(value_68)
                                                                local_t2p_l397_42544d1d8d_68 = value_68
                                                                _roots.scopes[-1].append(local_t2p_l397_42544d1d8d_68)
                                                            with _roots.heap.statement_context:
                                                                value_70 = local_t2p_l397_42544d1d8d_68
                                                                value_71 = _Cell(value_70)
                                                                _stmt_stack[-1].append(value_71)
                                                                value_72 = "error"
                                                                value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
                                                                _stmt_stack[-1].append(value_73)
                                                                value_74 = _Cell(value_73)
                                                                _stmt_stack[-1].append(value_74)
                                                                value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_71, value_74)
                                                                _stmt_stack[-1].append(value_75)
                                                                local_t2p_l398_6356d2a8f4_75 = value_75
                                                                _roots.scopes[-1].append(local_t2p_l398_6356d2a8f4_75)
                                                            with _roots.heap.statement_context:
                                                                value_77 = local_t2p_l397_42544d1d8d_68
                                                                value_78 = _Cell(value_77)
                                                                _stmt_stack[-1].append(value_78)
                                                                value_79 = local_t2p_l398_6356d2a8f4_75
                                                                value_80 = _Cell(value_79)
                                                                _stmt_stack[-1].append(value_80)
                                                                value_81 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_78, value_80)
                                                                _stmt_stack[-1].append(value_81)
                                                                local_t2p_l399_3667e9a70a_81 = value_81
                                                                _roots.scopes[-1].append(local_t2p_l399_3667e9a70a_81)
                                                            value_83 = local_t2p_l399_3667e9a70a_81
                                                            value_84 = _Cell(value_83)
                                                            _stmt_stack[-1].append(value_84)
                                                            value_85 = local_t2p_l397_42544d1d8d_68
                                                            value_86 = _Cell(value_85)
                                                            _stmt_stack[-1].append(value_86)
                                                            value_87 = local_t2p_l398_6356d2a8f4_75
                                                            value_88 = _Cell(value_87)
                                                            _stmt_stack[-1].append(value_88)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_89 = "[zustand devtools middleware] Unsupported action format"
                                                                    value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
                                                                    value_91 = _Cell(value_90)
                                                                    value_92 = _Vector([value_91], 1)
                                                                    local_t2p_l400_502dc902b0_92 = _roots.bind(_Cell(value_92))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_94 = _roots.keep(local_t2p_l400_502dc902b0_92)
                                                                value_95 = value_94
                                                            value_96 = _Cell(value_95)
                                                            _stmt_stack[-1].append(value_96)
                                                            value_97 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_84, value_86, value_88, value_96)
                                                            _stmt_stack[-1].append(value_97)
                                                            value_98 = value_97
                                                    with _roots.heap.statement_context:
                                                        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_99)
                                                        raise _Return(value_99)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_100 = state.global____npm_cache_packages_087394cbb9aede56c3_af632a4efd.get()
                                                _stmt_stack[-1].append(value_100)
                                                value_101 = _Cell(value_100)
                                                _stmt_stack[-1].append(value_101)
                                                value_102 = _Cell("parseJsonThen")
                                                _stmt_stack[-1].append(value_102)
                                                value_103 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_101, value_102)
                                                _stmt_stack[-1].append(value_103)
                                                value_104 = _Cell(value_103)
                                                _stmt_stack[-1].append(value_104)
                                                value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_105)
                                                value_106 = _Cell(value_105)
                                                _stmt_stack[-1].append(value_106)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_107 = local_t2p_l393_684f42a4bb_10.get()
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = _Cell(value_107)
                                                        _stmt_stack[-1].append(value_108)
                                                        value_109 = _Cell("payload")
                                                        _stmt_stack[-1].append(value_109)
                                                        value_110 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_108, value_109)
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = _Cell(value_110)
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = _Cell("")
                                                        _stmt_stack[-1].append(value_112)
                                                        value_113 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_113)
                                                        value_114 = _Cell("")
                                                        _stmt_stack[-1].append(value_114)
                                                        value_115 = _Cell(False)
                                                        _stmt_stack[-1].append(value_115)
                                                        value_116 = _Cell(True)
                                                        _stmt_stack[-1].append(value_116)
                                                        value_117 = local_t2p_l383_c3ad26a57c_0.get()
                                                        _stmt_stack[-1].append(value_117)
                                                        value_118 = _Cell(value_117)
                                                        _stmt_stack[-1].append(value_118)
                                                        value_119 = local_t2p_l384_0b8bfe78f7_1.get()
                                                        _stmt_stack[-1].append(value_119)
                                                        value_120 = _Cell(value_119)
                                                        _stmt_stack[-1].append(value_120)
                                                        value_121 = local_t2p_l388_6f31287587_5.get()
                                                        _stmt_stack[-1].append(value_121)
                                                        value_122 = _Cell(value_121)
                                                        _stmt_stack[-1].append(value_122)
                                                        def value_123(capture0, capture1, capture2):
                                                            def invoke(argument3, argument4, argument5, argument6):
                                                                return unit_d6ab9f6c6ccb.fn____npm_cache_packages_087394cbb9aede56c3_e127763abe(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                                            def clone():
                                                                value_124 = capture0.get()
                                                                value_125 = _storage._copy_e18b50ad06c684(value_124, True)
                                                                value_126 = _Cell(value_125)
                                                                value_127 = capture1.get()
                                                                value_128 = _Cell(value_127)
                                                                value_129 = capture2.get()
                                                                value_130 = _Cell(value_129)
                                                                return value_123(value_126, value_128, value_130)
                                                            return _Function(unit_d6ab9f6c6ccb.fn____npm_cache_packages_087394cbb9aede56c3_e127763abe, invoke, clone, state._function_code(unit_d6ab9f6c6ccb.fn____npm_cache_packages_087394cbb9aede56c3_e127763abe), (state, capture0, capture1, capture2,))
                                                        value_131 = _roots.keep(value_123(value_118, value_120, value_122))
                                                        value_132 = _Cell(value_131)
                                                        _stmt_stack[-1].append(value_132)
                                                        value_133 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_112, value_113, value_114, value_115, value_116, value_132)
                                                        _stmt_stack[-1].append(value_133)
                                                        value_134 = _Cell(value_133)
                                                        _stmt_stack[-1].append(value_134)
                                                        value_135 = _roots.keep(_Vector([value_111, value_134], 2))
                                                        local_t2p_l401_708029a851_135 = _roots.bind(_Cell(value_135))
                                                    value_137 = _roots.keep(local_t2p_l401_708029a851_135)
                                                    value_138 = value_137
                                                value_139 = _Cell(value_138)
                                                _stmt_stack[-1].append(value_139)
                                                value_140 = _Cell("parseJsonThen")
                                                _stmt_stack[-1].append(value_140)
                                                value_141 = _Cell(True)
                                                _stmt_stack[-1].append(value_141)
                                                value_142 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_104, value_106, value_139, value_140, value_141)
                                                _stmt_stack[-1].append(value_142)
                                                raise _Return(value_142)
                                        value_47()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_143 = local_t2p_l396_9ca710b6bd_25
                                    value_144 = value_143 <= 1
                                    if value_144:
                                        def value_145():
                                            nonlocal local_t2p_l396_9ca710b6bd_25
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_146 = local_t2p_l393_684f42a4bb_10.get()
                                                        _stmt_stack[-1].append(value_146)
                                                        value_147 = _Cell(value_146)
                                                        _stmt_stack[-1].append(value_147)
                                                        value_148 = _Cell("payload")
                                                        _stmt_stack[-1].append(value_148)
                                                        value_149 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_147, value_148)
                                                        _stmt_stack[-1].append(value_149)
                                                        value_150 = _Cell(value_149)
                                                        _stmt_stack[-1].append(value_150)
                                                        value_151 = _Cell("type")
                                                        _stmt_stack[-1].append(value_151)
                                                        value_152 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_150, value_151)
                                                        _stmt_stack[-1].append(value_152)
                                                        local_t2p_l402_f15f260e94_152 = value_152
                                                        _roots.scopes[-1].append(local_t2p_l402_f15f260e94_152)
                                                    try:
                                                        local_t2p_l403_6b35d8057f_153 = 7
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_155 = None
                                                        try:
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_157 = local_t2p_l403_6b35d8057f_153
                                                                    value_158 = value_157 == 7
                                                                    value_159 = value_158
                                                                    if value_158:
                                                                        value_160 = local_t2p_l402_f15f260e94_152
                                                                        value_161 = "RESET"
                                                                        value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_161,))
                                                                        _stmt_stack[-1].append(value_162)
                                                                        value_163 = _storage._equal_e18b50ad06c684(value_160, value_162)
                                                                        value_159 = value_163
                                                                    if value_159:
                                                                        try:
                                                                            local_t2p_l403_6b35d8057f_153 = 0
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_164 = local_t2p_l403_6b35d8057f_153
                                                                    value_165 = value_164 == 7
                                                                    value_166 = value_165
                                                                    if value_165:
                                                                        value_167 = local_t2p_l402_f15f260e94_152
                                                                        value_168 = "COMMIT"
                                                                        value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_168,))
                                                                        _stmt_stack[-1].append(value_169)
                                                                        value_170 = _storage._equal_e18b50ad06c684(value_167, value_169)
                                                                        value_166 = value_170
                                                                    if value_166:
                                                                        try:
                                                                            local_t2p_l403_6b35d8057f_153 = 1
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_171 = local_t2p_l403_6b35d8057f_153
                                                                    value_172 = value_171 == 7
                                                                    value_173 = value_172
                                                                    if value_172:
                                                                        value_174 = local_t2p_l402_f15f260e94_152
                                                                        value_175 = "ROLLBACK"
                                                                        value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_175,))
                                                                        _stmt_stack[-1].append(value_176)
                                                                        value_177 = _storage._equal_e18b50ad06c684(value_174, value_176)
                                                                        value_173 = value_177
                                                                    if value_173:
                                                                        try:
                                                                            local_t2p_l403_6b35d8057f_153 = 2
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_178 = local_t2p_l403_6b35d8057f_153
                                                                    value_179 = value_178 == 7
                                                                    value_180 = value_179
                                                                    if value_179:
                                                                        value_181 = local_t2p_l402_f15f260e94_152
                                                                        value_182 = "JUMP_TO_STATE"
                                                                        value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_182,))
                                                                        _stmt_stack[-1].append(value_183)
                                                                        value_184 = _storage._equal_e18b50ad06c684(value_181, value_183)
                                                                        value_180 = value_184
                                                                    if value_180:
                                                                        try:
                                                                            local_t2p_l403_6b35d8057f_153 = 3
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_185 = local_t2p_l403_6b35d8057f_153
                                                                    value_186 = value_185 == 7
                                                                    value_187 = value_186
                                                                    if value_186:
                                                                        value_188 = local_t2p_l402_f15f260e94_152
                                                                        value_189 = "JUMP_TO_ACTION"
                                                                        value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_189,))
                                                                        _stmt_stack[-1].append(value_190)
                                                                        value_191 = _storage._equal_e18b50ad06c684(value_188, value_190)
                                                                        value_187 = value_191
                                                                    if value_187:
                                                                        try:
                                                                            local_t2p_l403_6b35d8057f_153 = 4
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_192 = local_t2p_l403_6b35d8057f_153
                                                                    value_193 = value_192 == 7
                                                                    value_194 = value_193
                                                                    if value_193:
                                                                        value_195 = local_t2p_l402_f15f260e94_152
                                                                        value_196 = "IMPORT_STATE"
                                                                        value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_196,))
                                                                        _stmt_stack[-1].append(value_197)
                                                                        value_198 = _storage._equal_e18b50ad06c684(value_195, value_197)
                                                                        value_194 = value_198
                                                                    if value_194:
                                                                        try:
                                                                            local_t2p_l403_6b35d8057f_153 = 5
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_199 = local_t2p_l403_6b35d8057f_153
                                                                    value_200 = value_199 == 7
                                                                    value_201 = value_200
                                                                    if value_200:
                                                                        value_202 = local_t2p_l402_f15f260e94_152
                                                                        value_203 = "PAUSE_RECORDING"
                                                                        value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_203,))
                                                                        _stmt_stack[-1].append(value_204)
                                                                        value_205 = _storage._equal_e18b50ad06c684(value_202, value_204)
                                                                        value_201 = value_205
                                                                    if value_201:
                                                                        try:
                                                                            local_t2p_l403_6b35d8057f_153 = 6
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_206 = local_t2p_l403_6b35d8057f_153
                                                                    value_207 = value_206 <= 0
                                                                    if value_207:
                                                                        with _roots.heap.statement_context:
                                                                            value_208 = local_t2p_l388_6f31287587_5.get()
                                                                            _stmt_stack[-1].append(value_208)
                                                                            value_209 = _Cell(value_208)
                                                                            _stmt_stack[-1].append(value_209)
                                                                            value_210 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_209)
                                                                            _stmt_stack[-1].append(value_210)
                                                                            value_211 = _Cell(value_210)
                                                                            _stmt_stack[-1].append(value_211)
                                                                            value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_212)
                                                                            value_213 = _Cell(value_212)
                                                                            _stmt_stack[-1].append(value_213)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_214 = local_t2p_l389_3da7494dc8_6.get()
                                                                                    _stmt_stack[-1].append(value_214)
                                                                                    value_215 = _Cell(value_214)
                                                                                    _stmt_stack[-1].append(value_215)
                                                                                    value_216 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_215)
                                                                                    _stmt_stack[-1].append(value_216)
                                                                                    value_217 = _Cell(value_216)
                                                                                    _stmt_stack[-1].append(value_217)
                                                                                    value_218 = _roots.keep(_Vector([value_217], 1))
                                                                                    local_t2p_l404_5f22ac6c13_218 = _roots.bind(_Cell(value_218))
                                                                                value_220 = _roots.keep(local_t2p_l404_5f22ac6c13_218)
                                                                                value_221 = value_220
                                                                            value_222 = _Cell(value_221)
                                                                            _stmt_stack[-1].append(value_222)
                                                                            value_223 = _Cell("setStateFromDevtools")
                                                                            _stmt_stack[-1].append(value_223)
                                                                            value_224 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_224)
                                                                            value_225 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_211, value_213, value_222, value_223, value_224)
                                                                            _stmt_stack[-1].append(value_225)
                                                                        with _roots.heap.statement_context:
                                                                            value_226 = local_t2p_l384_0b8bfe78f7_1.get()
                                                                            _stmt_stack[-1].append(value_226)
                                                                            value_227 = _Cell(value_226)
                                                                            _stmt_stack[-1].append(value_227)
                                                                            value_228 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_227)
                                                                            _stmt_stack[-1].append(value_228)
                                                                            value_229 = _Cell(value_228)
                                                                            _stmt_stack[-1].append(value_229)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_230 = 0.0
                                                                                    value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_230,))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_232 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                _stmt_stack[-1].append(value_232)
                                                                                value_233 = value_232
                                                                            value_234 = _Cell(value_233)
                                                                            _stmt_stack[-1].append(value_234)
                                                                            value_235 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_229, value_234)
                                                                            value_236 = value_235
                                                                            value_237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_236,))
                                                                            _stmt_stack[-1].append(value_237)
                                                                            value_238 = _Cell(value_237)
                                                                            _stmt_stack[-1].append(value_238)
                                                                            value_239 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_238)
                                                                            if value_239:
                                                                                with _roots.heap.statement_context:
                                                                                    value_240 = local_t2p_l386_24bcf44e94_3.get()
                                                                                    _stmt_stack[-1].append(value_240)
                                                                                    value_241 = _Cell(value_240)
                                                                                    _stmt_stack[-1].append(value_241)
                                                                                    value_242 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_241)
                                                                                    _stmt_stack[-1].append(value_242)
                                                                                    value_243 = _Cell(value_242)
                                                                                    _stmt_stack[-1].append(value_243)
                                                                                    value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                                    _stmt_stack[-1].append(value_244)
                                                                                    value_245 = _Cell(value_244)
                                                                                    _stmt_stack[-1].append(value_245)
                                                                                    value_246 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_243, value_245)
                                                                                    value_247 = value_246
                                                                                    value_248 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_247,))
                                                                                    _stmt_stack[-1].append(value_248)
                                                                                    value_249 = _Cell(value_248)
                                                                                    _stmt_stack[-1].append(value_249)
                                                                                    value_250 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_249)
                                                                                    if value_250:
                                                                                        def value_252():
                                                                                            nonlocal local_t2p_l396_9ca710b6bd_25, local_t2p_l403_6b35d8057f_153
                                                                                            with _roots.heap.scope_context:
                                                                                                try:
                                                                                                    value_253 = 0.0
                                                                                                    value_254 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_253,))
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                _stmt_stack[-1].append(value_255)
                                                                                                value_256 = value_255
                                                                                            return value_256
                                                                                        value_257 = _roots.keep(value_252())
                                                                                        value_251 = value_257
                                                                                    else:
                                                                                        def value_258():
                                                                                            nonlocal local_t2p_l396_9ca710b6bd_25, local_t2p_l403_6b35d8057f_153
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_259 = local_t2p_l386_24bcf44e94_3.get()
                                                                                                    _stmt_stack[-1].append(value_259)
                                                                                                    value_260 = _Cell(value_259)
                                                                                                    _stmt_stack[-1].append(value_260)
                                                                                                    value_261 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_260)
                                                                                                    _stmt_stack[-1].append(value_261)
                                                                                                    local_t2p_l405_1e5446f27f_261 = value_261
                                                                                                    _roots.scopes[-1].append(local_t2p_l405_1e5446f27f_261)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_263 = local_t2p_l405_1e5446f27f_261
                                                                                                    value_264 = _Cell(value_263)
                                                                                                    _stmt_stack[-1].append(value_264)
                                                                                                    value_265 = "init"
                                                                                                    value_266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_265,))
                                                                                                    _stmt_stack[-1].append(value_266)
                                                                                                    value_267 = _Cell(value_266)
                                                                                                    _stmt_stack[-1].append(value_267)
                                                                                                    value_268 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_264, value_267)
                                                                                                    _stmt_stack[-1].append(value_268)
                                                                                                    local_t2p_l406_d8306e591d_268 = value_268
                                                                                                    _roots.scopes[-1].append(local_t2p_l406_d8306e591d_268)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_270 = local_t2p_l405_1e5446f27f_261
                                                                                                    value_271 = _Cell(value_270)
                                                                                                    _stmt_stack[-1].append(value_271)
                                                                                                    value_272 = local_t2p_l406_d8306e591d_268
                                                                                                    value_273 = _Cell(value_272)
                                                                                                    _stmt_stack[-1].append(value_273)
                                                                                                    value_274 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_271, value_273)
                                                                                                    _stmt_stack[-1].append(value_274)
                                                                                                    local_t2p_l407_abe4c55afc_274 = value_274
                                                                                                    _roots.scopes[-1].append(local_t2p_l407_abe4c55afc_274)
                                                                                                value_276 = local_t2p_l407_abe4c55afc_274
                                                                                                value_277 = _Cell(value_276)
                                                                                                _stmt_stack[-1].append(value_277)
                                                                                                value_278 = local_t2p_l405_1e5446f27f_261
                                                                                                value_279 = _Cell(value_278)
                                                                                                _stmt_stack[-1].append(value_279)
                                                                                                value_280 = local_t2p_l406_d8306e591d_268
                                                                                                value_281 = _Cell(value_280)
                                                                                                _stmt_stack[-1].append(value_281)
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        with _roots.heap.scope_context:
                                                                                                            try:
                                                                                                                value_282 = local_t2p_l383_c3ad26a57c_0.get()
                                                                                                                local_t2p_l408_0278637f05_282 = value_282
                                                                                                                _roots.scopes[-1].append(local_t2p_l408_0278637f05_282)
                                                                                                            finally:
                                                                                                                if _stmt_heap.tables:
                                                                                                                    _stmt_heap.work += 1
                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                        _stmt_heap.collect()
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_284 = local_t2p_l408_0278637f05_282
                                                                                                                value_285 = _Cell(value_284)
                                                                                                                _stmt_stack[-1].append(value_285)
                                                                                                                value_286 = "getState"
                                                                                                                value_287 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_286,))
                                                                                                                _stmt_stack[-1].append(value_287)
                                                                                                                value_288 = _Cell(value_287)
                                                                                                                _stmt_stack[-1].append(value_288)
                                                                                                                value_289 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_285, value_288)
                                                                                                                _stmt_stack[-1].append(value_289)
                                                                                                                local_t2p_l409_9f61996219_289 = value_289
                                                                                                                _roots.scopes[-1].append(local_t2p_l409_9f61996219_289)
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_291 = local_t2p_l408_0278637f05_282
                                                                                                                value_292 = _Cell(value_291)
                                                                                                                _stmt_stack[-1].append(value_292)
                                                                                                                value_293 = local_t2p_l409_9f61996219_289
                                                                                                                value_294 = _Cell(value_293)
                                                                                                                _stmt_stack[-1].append(value_294)
                                                                                                                value_295 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_292, value_294)
                                                                                                                _stmt_stack[-1].append(value_295)
                                                                                                                local_t2p_l410_988862de5b_295 = value_295
                                                                                                                _roots.scopes[-1].append(local_t2p_l410_988862de5b_295)
                                                                                                            value_297 = local_t2p_l410_988862de5b_295
                                                                                                            value_298 = _Cell(value_297)
                                                                                                            _stmt_stack[-1].append(value_298)
                                                                                                            value_299 = local_t2p_l408_0278637f05_282
                                                                                                            value_300 = _Cell(value_299)
                                                                                                            _stmt_stack[-1].append(value_300)
                                                                                                            value_301 = local_t2p_l409_9f61996219_289
                                                                                                            value_302 = _Cell(value_301)
                                                                                                            _stmt_stack[-1].append(value_302)
                                                                                                            with _roots.heap.scope_context:
                                                                                                                try:
                                                                                                                    value_303 = _Vector([], 0)
                                                                                                                    local_t2p_l411_d1da75cbbd_303 = _roots.bind(_Cell(value_303))
                                                                                                                finally:
                                                                                                                    if _stmt_heap.tables:
                                                                                                                        _stmt_heap.work += 1
                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                            _stmt_heap.collect()
                                                                                                                value_305 = _roots.keep(local_t2p_l411_d1da75cbbd_303)
                                                                                                                value_306 = value_305
                                                                                                            value_307 = _Cell(value_306)
                                                                                                            _stmt_stack[-1].append(value_307)
                                                                                                            value_308 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_298, value_300, value_302, value_307)
                                                                                                            _stmt_stack[-1].append(value_308)
                                                                                                            value_309 = value_308
                                                                                                        value_310 = _Cell(value_309)
                                                                                                        _stmt_stack[-1].append(value_310)
                                                                                                        value_311 = _roots.keep(_Vector([value_310], 1))
                                                                                                        local_t2p_l412_d6f2a82f83_311 = _roots.bind(_Cell(value_311))
                                                                                                    value_313 = _roots.keep(local_t2p_l412_d6f2a82f83_311)
                                                                                                    value_314 = value_313
                                                                                                value_315 = _Cell(value_314)
                                                                                                _stmt_stack[-1].append(value_315)
                                                                                                value_316 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_277, value_279, value_281, value_315)
                                                                                                _stmt_stack[-1].append(value_316)
                                                                                                value_317 = value_316
                                                                                            return value_317
                                                                                        value_318 = _roots.keep(value_258())
                                                                                        value_251 = value_318
                                                                                    raise _Return(value_251)
                                                                            else:
                                                                                pass
                                                                        with _roots.heap.statement_context:
                                                                            value_319 = local_t2p_l386_24bcf44e94_3.get()
                                                                            _stmt_stack[-1].append(value_319)
                                                                            value_320 = _Cell(value_319)
                                                                            _stmt_stack[-1].append(value_320)
                                                                            value_321 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_320)
                                                                            _stmt_stack[-1].append(value_321)
                                                                            value_322 = _Cell(value_321)
                                                                            _stmt_stack[-1].append(value_322)
                                                                            value_323 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                            _stmt_stack[-1].append(value_323)
                                                                            value_324 = _Cell(value_323)
                                                                            _stmt_stack[-1].append(value_324)
                                                                            value_325 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_322, value_324)
                                                                            value_326 = value_325
                                                                            value_327 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_326,))
                                                                            _stmt_stack[-1].append(value_327)
                                                                            value_328 = _Cell(value_327)
                                                                            _stmt_stack[-1].append(value_328)
                                                                            value_329 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_328)
                                                                            if value_329:
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_331 = 0.0
                                                                                        value_332 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_331,))
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    value_333 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                    _stmt_stack[-1].append(value_333)
                                                                                    value_334 = value_333
                                                                                value_330 = value_334
                                                                            else:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_335 = local_t2p_l386_24bcf44e94_3.get()
                                                                                        _stmt_stack[-1].append(value_335)
                                                                                        value_336 = _Cell(value_335)
                                                                                        _stmt_stack[-1].append(value_336)
                                                                                        value_337 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_336)
                                                                                        _stmt_stack[-1].append(value_337)
                                                                                        local_t2p_l413_db0194291d_337 = value_337
                                                                                        _roots.scopes[-1].append(local_t2p_l413_db0194291d_337)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_339 = local_t2p_l413_db0194291d_337
                                                                                        value_340 = _Cell(value_339)
                                                                                        _stmt_stack[-1].append(value_340)
                                                                                        value_341 = "init"
                                                                                        value_342 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_341,))
                                                                                        _stmt_stack[-1].append(value_342)
                                                                                        value_343 = _Cell(value_342)
                                                                                        _stmt_stack[-1].append(value_343)
                                                                                        value_344 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_340, value_343)
                                                                                        _stmt_stack[-1].append(value_344)
                                                                                        local_t2p_l414_2e85eb511f_344 = value_344
                                                                                        _roots.scopes[-1].append(local_t2p_l414_2e85eb511f_344)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_346 = local_t2p_l413_db0194291d_337
                                                                                        value_347 = _Cell(value_346)
                                                                                        _stmt_stack[-1].append(value_347)
                                                                                        value_348 = local_t2p_l414_2e85eb511f_344
                                                                                        value_349 = _Cell(value_348)
                                                                                        _stmt_stack[-1].append(value_349)
                                                                                        value_350 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_347, value_349)
                                                                                        _stmt_stack[-1].append(value_350)
                                                                                        local_t2p_l415_301f0c8f2d_350 = value_350
                                                                                        _roots.scopes[-1].append(local_t2p_l415_301f0c8f2d_350)
                                                                                    value_352 = local_t2p_l415_301f0c8f2d_350
                                                                                    value_353 = _Cell(value_352)
                                                                                    _stmt_stack[-1].append(value_353)
                                                                                    value_354 = local_t2p_l413_db0194291d_337
                                                                                    value_355 = _Cell(value_354)
                                                                                    _stmt_stack[-1].append(value_355)
                                                                                    value_356 = local_t2p_l414_2e85eb511f_344
                                                                                    value_357 = _Cell(value_356)
                                                                                    _stmt_stack[-1].append(value_357)
                                                                                    def value_358():
                                                                                        nonlocal local_t2p_l396_9ca710b6bd_25, local_t2p_l403_6b35d8057f_153
                                                                                        with _roots.heap.scope_context:
                                                                                            with _roots.heap.statement_context:
                                                                                                value_359 = state.global____npm_cache_packages_087394cbb9aede56c3_8cddb70353.get()
                                                                                                _stmt_stack[-1].append(value_359)
                                                                                                value_360 = _Cell(value_359)
                                                                                                _stmt_stack[-1].append(value_360)
                                                                                                value_361 = _Cell("getTrackedConnectionState")
                                                                                                _stmt_stack[-1].append(value_361)
                                                                                                value_362 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_360, value_361)
                                                                                                _stmt_stack[-1].append(value_362)
                                                                                                value_363 = _Cell(value_362)
                                                                                                _stmt_stack[-1].append(value_363)
                                                                                                value_364 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                _stmt_stack[-1].append(value_364)
                                                                                                value_365 = _Cell(value_364)
                                                                                                _stmt_stack[-1].append(value_365)
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_366 = local_t2p_l385_56d5c46ce1_2.get()
                                                                                                        _stmt_stack[-1].append(value_366)
                                                                                                        value_367 = _Cell(value_366)
                                                                                                        _stmt_stack[-1].append(value_367)
                                                                                                        value_368 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_367)
                                                                                                        _stmt_stack[-1].append(value_368)
                                                                                                        value_369 = _Cell(value_368)
                                                                                                        _stmt_stack[-1].append(value_369)
                                                                                                        value_370 = _Cell("name")
                                                                                                        _stmt_stack[-1].append(value_370)
                                                                                                        value_371 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_369, value_370)
                                                                                                        _stmt_stack[-1].append(value_371)
                                                                                                        value_372 = _Cell(value_371)
                                                                                                        _stmt_stack[-1].append(value_372)
                                                                                                        value_373 = _roots.keep(_Vector([value_372], 1))
                                                                                                        local_t2p_l416_80449e707c_373 = _roots.bind(_Cell(value_373))
                                                                                                    value_375 = _roots.keep(local_t2p_l416_80449e707c_373)
                                                                                                    value_376 = value_375
                                                                                                value_377 = _Cell(value_376)
                                                                                                _stmt_stack[-1].append(value_377)
                                                                                                value_378 = _Cell("getTrackedConnectionState")
                                                                                                _stmt_stack[-1].append(value_378)
                                                                                                value_379 = _Cell(True)
                                                                                                _stmt_stack[-1].append(value_379)
                                                                                                value_380 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_363, value_365, value_377, value_378, value_379)
                                                                                                _stmt_stack[-1].append(value_380)
                                                                                                value_381 = _Cell(value_380)
                                                                                                _stmt_stack[-1].append(value_381)
                                                                                                value_382 = _roots.keep(_Vector([value_381], 1))
                                                                                                local_t2p_l417_d86c330bbb_382 = _roots.bind(_Cell(value_382))
                                                                                            value_384 = _roots.keep(local_t2p_l417_d86c330bbb_382)
                                                                                            value_385 = value_384
                                                                                        return value_385
                                                                                    value_386 = _roots.keep(value_358())
                                                                                    value_387 = _Cell(value_386)
                                                                                    _stmt_stack[-1].append(value_387)
                                                                                    value_388 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_353, value_355, value_357, value_387)
                                                                                    _stmt_stack[-1].append(value_388)
                                                                                    value_389 = value_388
                                                                                value_330 = value_389
                                                                            raise _Return(value_330)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_390 = local_t2p_l403_6b35d8057f_153
                                                                    value_391 = value_390 <= 1
                                                                    if value_391:
                                                                        with _roots.heap.statement_context:
                                                                            value_392 = local_t2p_l384_0b8bfe78f7_1.get()
                                                                            _stmt_stack[-1].append(value_392)
                                                                            value_393 = _Cell(value_392)
                                                                            _stmt_stack[-1].append(value_393)
                                                                            value_394 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_393)
                                                                            _stmt_stack[-1].append(value_394)
                                                                            value_395 = _Cell(value_394)
                                                                            _stmt_stack[-1].append(value_395)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_396 = 0.0
                                                                                    value_397 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_396,))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_398 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                _stmt_stack[-1].append(value_398)
                                                                                value_399 = value_398
                                                                            value_400 = _Cell(value_399)
                                                                            _stmt_stack[-1].append(value_400)
                                                                            value_401 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_395, value_400)
                                                                            value_402 = value_401
                                                                            value_403 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_402,))
                                                                            _stmt_stack[-1].append(value_403)
                                                                            value_404 = _Cell(value_403)
                                                                            _stmt_stack[-1].append(value_404)
                                                                            value_405 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_404)
                                                                            if value_405:
                                                                                with _roots.heap.statement_context:
                                                                                    value_406 = local_t2p_l386_24bcf44e94_3.get()
                                                                                    _stmt_stack[-1].append(value_406)
                                                                                    value_407 = _Cell(value_406)
                                                                                    _stmt_stack[-1].append(value_407)
                                                                                    value_408 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_407)
                                                                                    _stmt_stack[-1].append(value_408)
                                                                                    value_409 = _Cell(value_408)
                                                                                    _stmt_stack[-1].append(value_409)
                                                                                    value_410 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                                    _stmt_stack[-1].append(value_410)
                                                                                    value_411 = _Cell(value_410)
                                                                                    _stmt_stack[-1].append(value_411)
                                                                                    value_412 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_409, value_411)
                                                                                    value_413 = value_412
                                                                                    value_414 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_413,))
                                                                                    _stmt_stack[-1].append(value_414)
                                                                                    value_415 = _Cell(value_414)
                                                                                    _stmt_stack[-1].append(value_415)
                                                                                    value_416 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_415)
                                                                                    if value_416:
                                                                                        def value_418():
                                                                                            nonlocal local_t2p_l396_9ca710b6bd_25, local_t2p_l403_6b35d8057f_153
                                                                                            with _roots.heap.scope_context:
                                                                                                try:
                                                                                                    value_419 = 0.0
                                                                                                    value_420 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_419,))
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                value_421 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                _stmt_stack[-1].append(value_421)
                                                                                                value_422 = value_421
                                                                                            return value_422
                                                                                        value_423 = _roots.keep(value_418())
                                                                                        value_417 = value_423
                                                                                    else:
                                                                                        def value_424():
                                                                                            nonlocal local_t2p_l396_9ca710b6bd_25, local_t2p_l403_6b35d8057f_153
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_425 = local_t2p_l386_24bcf44e94_3.get()
                                                                                                    _stmt_stack[-1].append(value_425)
                                                                                                    value_426 = _Cell(value_425)
                                                                                                    _stmt_stack[-1].append(value_426)
                                                                                                    value_427 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_426)
                                                                                                    _stmt_stack[-1].append(value_427)
                                                                                                    local_t2p_l418_86f5d81ddc_427 = value_427
                                                                                                    _roots.scopes[-1].append(local_t2p_l418_86f5d81ddc_427)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_429 = local_t2p_l418_86f5d81ddc_427
                                                                                                    value_430 = _Cell(value_429)
                                                                                                    _stmt_stack[-1].append(value_430)
                                                                                                    value_431 = "init"
                                                                                                    value_432 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_431,))
                                                                                                    _stmt_stack[-1].append(value_432)
                                                                                                    value_433 = _Cell(value_432)
                                                                                                    _stmt_stack[-1].append(value_433)
                                                                                                    value_434 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_430, value_433)
                                                                                                    _stmt_stack[-1].append(value_434)
                                                                                                    local_t2p_l419_2e543eb58d_434 = value_434
                                                                                                    _roots.scopes[-1].append(local_t2p_l419_2e543eb58d_434)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_436 = local_t2p_l418_86f5d81ddc_427
                                                                                                    value_437 = _Cell(value_436)
                                                                                                    _stmt_stack[-1].append(value_437)
                                                                                                    value_438 = local_t2p_l419_2e543eb58d_434
                                                                                                    value_439 = _Cell(value_438)
                                                                                                    _stmt_stack[-1].append(value_439)
                                                                                                    value_440 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_437, value_439)
                                                                                                    _stmt_stack[-1].append(value_440)
                                                                                                    local_t2p_l420_2323411c5e_440 = value_440
                                                                                                    _roots.scopes[-1].append(local_t2p_l420_2323411c5e_440)
                                                                                                value_442 = local_t2p_l420_2323411c5e_440
                                                                                                value_443 = _Cell(value_442)
                                                                                                _stmt_stack[-1].append(value_443)
                                                                                                value_444 = local_t2p_l418_86f5d81ddc_427
                                                                                                value_445 = _Cell(value_444)
                                                                                                _stmt_stack[-1].append(value_445)
                                                                                                value_446 = local_t2p_l419_2e543eb58d_434
                                                                                                value_447 = _Cell(value_446)
                                                                                                _stmt_stack[-1].append(value_447)
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        with _roots.heap.scope_context:
                                                                                                            try:
                                                                                                                value_448 = local_t2p_l383_c3ad26a57c_0.get()
                                                                                                                local_t2p_l421_8683cd7679_448 = value_448
                                                                                                                _roots.scopes[-1].append(local_t2p_l421_8683cd7679_448)
                                                                                                            finally:
                                                                                                                if _stmt_heap.tables:
                                                                                                                    _stmt_heap.work += 1
                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                        _stmt_heap.collect()
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_450 = local_t2p_l421_8683cd7679_448
                                                                                                                value_451 = _Cell(value_450)
                                                                                                                _stmt_stack[-1].append(value_451)
                                                                                                                value_452 = "getState"
                                                                                                                value_453 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_452,))
                                                                                                                _stmt_stack[-1].append(value_453)
                                                                                                                value_454 = _Cell(value_453)
                                                                                                                _stmt_stack[-1].append(value_454)
                                                                                                                value_455 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_451, value_454)
                                                                                                                _stmt_stack[-1].append(value_455)
                                                                                                                local_t2p_l422_e0d8907585_455 = value_455
                                                                                                                _roots.scopes[-1].append(local_t2p_l422_e0d8907585_455)
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_457 = local_t2p_l421_8683cd7679_448
                                                                                                                value_458 = _Cell(value_457)
                                                                                                                _stmt_stack[-1].append(value_458)
                                                                                                                value_459 = local_t2p_l422_e0d8907585_455
                                                                                                                value_460 = _Cell(value_459)
                                                                                                                _stmt_stack[-1].append(value_460)
                                                                                                                value_461 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_458, value_460)
                                                                                                                _stmt_stack[-1].append(value_461)
                                                                                                                local_t2p_l423_fc274b76e1_461 = value_461
                                                                                                                _roots.scopes[-1].append(local_t2p_l423_fc274b76e1_461)
                                                                                                            value_463 = local_t2p_l423_fc274b76e1_461
                                                                                                            value_464 = _Cell(value_463)
                                                                                                            _stmt_stack[-1].append(value_464)
                                                                                                            value_465 = local_t2p_l421_8683cd7679_448
                                                                                                            value_466 = _Cell(value_465)
                                                                                                            _stmt_stack[-1].append(value_466)
                                                                                                            value_467 = local_t2p_l422_e0d8907585_455
                                                                                                            value_468 = _Cell(value_467)
                                                                                                            _stmt_stack[-1].append(value_468)
                                                                                                            with _roots.heap.scope_context:
                                                                                                                try:
                                                                                                                    value_469 = _Vector([], 0)
                                                                                                                    local_t2p_l424_7b20a309d4_469 = _roots.bind(_Cell(value_469))
                                                                                                                finally:
                                                                                                                    if _stmt_heap.tables:
                                                                                                                        _stmt_heap.work += 1
                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                            _stmt_heap.collect()
                                                                                                                value_471 = _roots.keep(local_t2p_l424_7b20a309d4_469)
                                                                                                                value_472 = value_471
                                                                                                            value_473 = _Cell(value_472)
                                                                                                            _stmt_stack[-1].append(value_473)
                                                                                                            value_474 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_464, value_466, value_468, value_473)
                                                                                                            _stmt_stack[-1].append(value_474)
                                                                                                            value_475 = value_474
                                                                                                        value_476 = _Cell(value_475)
                                                                                                        _stmt_stack[-1].append(value_476)
                                                                                                        value_477 = _roots.keep(_Vector([value_476], 1))
                                                                                                        local_t2p_l425_ecf64a3b95_477 = _roots.bind(_Cell(value_477))
                                                                                                    value_479 = _roots.keep(local_t2p_l425_ecf64a3b95_477)
                                                                                                    value_480 = value_479
                                                                                                value_481 = _Cell(value_480)
                                                                                                _stmt_stack[-1].append(value_481)
                                                                                                value_482 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_443, value_445, value_447, value_481)
                                                                                                _stmt_stack[-1].append(value_482)
                                                                                                value_483 = value_482
                                                                                            return value_483
                                                                                        value_484 = _roots.keep(value_424())
                                                                                        value_417 = value_484
                                                                                with _roots.heap.statement_context:
                                                                                    value_485 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                    _stmt_stack[-1].append(value_485)
                                                                                    raise _Return(value_485)
                                                                            else:
                                                                                pass
                                                                        with _roots.heap.statement_context:
                                                                            value_486 = local_t2p_l386_24bcf44e94_3.get()
                                                                            _stmt_stack[-1].append(value_486)
                                                                            value_487 = _Cell(value_486)
                                                                            _stmt_stack[-1].append(value_487)
                                                                            value_488 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_487)
                                                                            _stmt_stack[-1].append(value_488)
                                                                            value_489 = _Cell(value_488)
                                                                            _stmt_stack[-1].append(value_489)
                                                                            value_490 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                            _stmt_stack[-1].append(value_490)
                                                                            value_491 = _Cell(value_490)
                                                                            _stmt_stack[-1].append(value_491)
                                                                            value_492 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_489, value_491)
                                                                            value_493 = value_492
                                                                            value_494 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_493,))
                                                                            _stmt_stack[-1].append(value_494)
                                                                            value_495 = _Cell(value_494)
                                                                            _stmt_stack[-1].append(value_495)
                                                                            value_496 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_495)
                                                                            if value_496:
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_498 = 0.0
                                                                                        value_499 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_498,))
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    value_500 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                    _stmt_stack[-1].append(value_500)
                                                                                    value_501 = value_500
                                                                                value_497 = value_501
                                                                            else:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_502 = local_t2p_l386_24bcf44e94_3.get()
                                                                                        _stmt_stack[-1].append(value_502)
                                                                                        value_503 = _Cell(value_502)
                                                                                        _stmt_stack[-1].append(value_503)
                                                                                        value_504 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_503)
                                                                                        _stmt_stack[-1].append(value_504)
                                                                                        local_t2p_l426_7af04a8f4d_504 = value_504
                                                                                        _roots.scopes[-1].append(local_t2p_l426_7af04a8f4d_504)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_506 = local_t2p_l426_7af04a8f4d_504
                                                                                        value_507 = _Cell(value_506)
                                                                                        _stmt_stack[-1].append(value_507)
                                                                                        value_508 = "init"
                                                                                        value_509 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_508,))
                                                                                        _stmt_stack[-1].append(value_509)
                                                                                        value_510 = _Cell(value_509)
                                                                                        _stmt_stack[-1].append(value_510)
                                                                                        value_511 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_507, value_510)
                                                                                        _stmt_stack[-1].append(value_511)
                                                                                        local_t2p_l427_7597dba74e_511 = value_511
                                                                                        _roots.scopes[-1].append(local_t2p_l427_7597dba74e_511)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_513 = local_t2p_l426_7af04a8f4d_504
                                                                                        value_514 = _Cell(value_513)
                                                                                        _stmt_stack[-1].append(value_514)
                                                                                        value_515 = local_t2p_l427_7597dba74e_511
                                                                                        value_516 = _Cell(value_515)
                                                                                        _stmt_stack[-1].append(value_516)
                                                                                        value_517 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_514, value_516)
                                                                                        _stmt_stack[-1].append(value_517)
                                                                                        local_t2p_l428_bb839307d8_517 = value_517
                                                                                        _roots.scopes[-1].append(local_t2p_l428_bb839307d8_517)
                                                                                    value_519 = local_t2p_l428_bb839307d8_517
                                                                                    value_520 = _Cell(value_519)
                                                                                    _stmt_stack[-1].append(value_520)
                                                                                    value_521 = local_t2p_l426_7af04a8f4d_504
                                                                                    value_522 = _Cell(value_521)
                                                                                    _stmt_stack[-1].append(value_522)
                                                                                    value_523 = local_t2p_l427_7597dba74e_511
                                                                                    value_524 = _Cell(value_523)
                                                                                    _stmt_stack[-1].append(value_524)
                                                                                    def value_525():
                                                                                        nonlocal local_t2p_l396_9ca710b6bd_25, local_t2p_l403_6b35d8057f_153
                                                                                        with _roots.heap.scope_context:
                                                                                            with _roots.heap.statement_context:
                                                                                                value_526 = state.global____npm_cache_packages_087394cbb9aede56c3_8cddb70353.get()
                                                                                                _stmt_stack[-1].append(value_526)
                                                                                                value_527 = _Cell(value_526)
                                                                                                _stmt_stack[-1].append(value_527)
                                                                                                value_528 = _Cell("getTrackedConnectionState")
                                                                                                _stmt_stack[-1].append(value_528)
                                                                                                value_529 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_527, value_528)
                                                                                                _stmt_stack[-1].append(value_529)
                                                                                                value_530 = _Cell(value_529)
                                                                                                _stmt_stack[-1].append(value_530)
                                                                                                value_531 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                _stmt_stack[-1].append(value_531)
                                                                                                value_532 = _Cell(value_531)
                                                                                                _stmt_stack[-1].append(value_532)
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_533 = local_t2p_l385_56d5c46ce1_2.get()
                                                                                                        _stmt_stack[-1].append(value_533)
                                                                                                        value_534 = _Cell(value_533)
                                                                                                        _stmt_stack[-1].append(value_534)
                                                                                                        value_535 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_534)
                                                                                                        _stmt_stack[-1].append(value_535)
                                                                                                        value_536 = _Cell(value_535)
                                                                                                        _stmt_stack[-1].append(value_536)
                                                                                                        value_537 = _Cell("name")
                                                                                                        _stmt_stack[-1].append(value_537)
                                                                                                        value_538 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_536, value_537)
                                                                                                        _stmt_stack[-1].append(value_538)
                                                                                                        value_539 = _Cell(value_538)
                                                                                                        _stmt_stack[-1].append(value_539)
                                                                                                        value_540 = _roots.keep(_Vector([value_539], 1))
                                                                                                        local_t2p_l429_566fb868c4_540 = _roots.bind(_Cell(value_540))
                                                                                                    value_542 = _roots.keep(local_t2p_l429_566fb868c4_540)
                                                                                                    value_543 = value_542
                                                                                                value_544 = _Cell(value_543)
                                                                                                _stmt_stack[-1].append(value_544)
                                                                                                value_545 = _Cell("getTrackedConnectionState")
                                                                                                _stmt_stack[-1].append(value_545)
                                                                                                value_546 = _Cell(True)
                                                                                                _stmt_stack[-1].append(value_546)
                                                                                                value_547 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_530, value_532, value_544, value_545, value_546)
                                                                                                _stmt_stack[-1].append(value_547)
                                                                                                value_548 = _Cell(value_547)
                                                                                                _stmt_stack[-1].append(value_548)
                                                                                                value_549 = _roots.keep(_Vector([value_548], 1))
                                                                                                local_t2p_l430_688a88d892_549 = _roots.bind(_Cell(value_549))
                                                                                            value_551 = _roots.keep(local_t2p_l430_688a88d892_549)
                                                                                            value_552 = value_551
                                                                                        return value_552
                                                                                    value_553 = _roots.keep(value_525())
                                                                                    value_554 = _Cell(value_553)
                                                                                    _stmt_stack[-1].append(value_554)
                                                                                    value_555 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_520, value_522, value_524, value_554)
                                                                                    _stmt_stack[-1].append(value_555)
                                                                                    value_556 = value_555
                                                                                value_497 = value_556
                                                                            raise _Return(value_497)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_557 = local_t2p_l403_6b35d8057f_153
                                                                    value_558 = value_557 <= 2
                                                                    if value_558:
                                                                        with _roots.heap.statement_context:
                                                                            value_559 = state.global____npm_cache_packages_087394cbb9aede56c3_af632a4efd.get()
                                                                            _stmt_stack[-1].append(value_559)
                                                                            value_560 = _Cell(value_559)
                                                                            _stmt_stack[-1].append(value_560)
                                                                            value_561 = _Cell("parseJsonThen")
                                                                            _stmt_stack[-1].append(value_561)
                                                                            value_562 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_560, value_561)
                                                                            _stmt_stack[-1].append(value_562)
                                                                            value_563 = _Cell(value_562)
                                                                            _stmt_stack[-1].append(value_563)
                                                                            value_564 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_564)
                                                                            value_565 = _Cell(value_564)
                                                                            _stmt_stack[-1].append(value_565)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_566 = local_t2p_l393_684f42a4bb_10.get()
                                                                                    _stmt_stack[-1].append(value_566)
                                                                                    value_567 = _Cell(value_566)
                                                                                    _stmt_stack[-1].append(value_567)
                                                                                    value_568 = _Cell("state")
                                                                                    _stmt_stack[-1].append(value_568)
                                                                                    value_569 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_567, value_568)
                                                                                    _stmt_stack[-1].append(value_569)
                                                                                    value_570 = _Cell(value_569)
                                                                                    _stmt_stack[-1].append(value_570)
                                                                                    value_571 = _Cell("")
                                                                                    _stmt_stack[-1].append(value_571)
                                                                                    value_572 = _Cell(1.0)
                                                                                    _stmt_stack[-1].append(value_572)
                                                                                    value_573 = _Cell("")
                                                                                    _stmt_stack[-1].append(value_573)
                                                                                    value_574 = _Cell(False)
                                                                                    _stmt_stack[-1].append(value_574)
                                                                                    value_575 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_575)
                                                                                    value_576 = local_t2p_l383_c3ad26a57c_0.get()
                                                                                    _stmt_stack[-1].append(value_576)
                                                                                    value_577 = _Cell(value_576)
                                                                                    _stmt_stack[-1].append(value_577)
                                                                                    value_578 = local_t2p_l384_0b8bfe78f7_1.get()
                                                                                    _stmt_stack[-1].append(value_578)
                                                                                    value_579 = _Cell(value_578)
                                                                                    _stmt_stack[-1].append(value_579)
                                                                                    value_580 = local_t2p_l385_56d5c46ce1_2.get()
                                                                                    _stmt_stack[-1].append(value_580)
                                                                                    value_581 = _Cell(value_580)
                                                                                    _stmt_stack[-1].append(value_581)
                                                                                    value_582 = local_t2p_l386_24bcf44e94_3.get()
                                                                                    _stmt_stack[-1].append(value_582)
                                                                                    value_583 = _Cell(value_582)
                                                                                    _stmt_stack[-1].append(value_583)
                                                                                    value_584 = local_t2p_l388_6f31287587_5.get()
                                                                                    _stmt_stack[-1].append(value_584)
                                                                                    value_585 = _Cell(value_584)
                                                                                    _stmt_stack[-1].append(value_585)
                                                                                    def value_586(capture0, capture1, capture2, capture3, capture4):
                                                                                        def invoke(argument5, argument6, argument7, argument8):
                                                                                            return unit_8b118f05f99e.fn____npm_cache_packages_087394cbb9aede56c3_343b4361b5(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                                                                                        def clone():
                                                                                            value_587 = capture0.get()
                                                                                            value_588 = _storage._copy_e18b50ad06c684(value_587, True)
                                                                                            value_589 = _Cell(value_588)
                                                                                            value_590 = capture1.get()
                                                                                            value_591 = _Cell(value_590)
                                                                                            value_592 = capture2.get()
                                                                                            value_593 = _Cell(value_592)
                                                                                            value_594 = capture3.get()
                                                                                            value_595 = _Cell(value_594)
                                                                                            value_596 = capture4.get()
                                                                                            value_597 = _Cell(value_596)
                                                                                            return value_586(value_589, value_591, value_593, value_595, value_597)
                                                                                        return _Function(unit_8b118f05f99e.fn____npm_cache_packages_087394cbb9aede56c3_343b4361b5, invoke, clone, state._function_code(unit_8b118f05f99e.fn____npm_cache_packages_087394cbb9aede56c3_343b4361b5), (state, capture0, capture1, capture2, capture3, capture4,))
                                                                                    value_598 = _roots.keep(value_586(value_577, value_579, value_581, value_583, value_585))
                                                                                    value_599 = _Cell(value_598)
                                                                                    _stmt_stack[-1].append(value_599)
                                                                                    value_600 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_571, value_572, value_573, value_574, value_575, value_599)
                                                                                    _stmt_stack[-1].append(value_600)
                                                                                    value_601 = _Cell(value_600)
                                                                                    _stmt_stack[-1].append(value_601)
                                                                                    value_602 = _roots.keep(_Vector([value_570, value_601], 2))
                                                                                    local_t2p_l431_a3c7a6ae7b_602 = _roots.bind(_Cell(value_602))
                                                                                value_604 = _roots.keep(local_t2p_l431_a3c7a6ae7b_602)
                                                                                value_605 = value_604
                                                                            value_606 = _Cell(value_605)
                                                                            _stmt_stack[-1].append(value_606)
                                                                            value_607 = _Cell("parseJsonThen")
                                                                            _stmt_stack[-1].append(value_607)
                                                                            value_608 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_608)
                                                                            value_609 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_563, value_565, value_606, value_607, value_608)
                                                                            _stmt_stack[-1].append(value_609)
                                                                            raise _Return(value_609)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_610 = local_t2p_l403_6b35d8057f_153
                                                                    value_611 = value_610 <= 3
                                                                    if value_611:
                                                                        pass
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_612 = local_t2p_l403_6b35d8057f_153
                                                                    value_613 = value_612 <= 4
                                                                    if value_613:
                                                                        with _roots.heap.statement_context:
                                                                            value_614 = state.global____npm_cache_packages_087394cbb9aede56c3_af632a4efd.get()
                                                                            _stmt_stack[-1].append(value_614)
                                                                            value_615 = _Cell(value_614)
                                                                            _stmt_stack[-1].append(value_615)
                                                                            value_616 = _Cell("parseJsonThen")
                                                                            _stmt_stack[-1].append(value_616)
                                                                            value_617 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_615, value_616)
                                                                            _stmt_stack[-1].append(value_617)
                                                                            value_618 = _Cell(value_617)
                                                                            _stmt_stack[-1].append(value_618)
                                                                            value_619 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_619)
                                                                            value_620 = _Cell(value_619)
                                                                            _stmt_stack[-1].append(value_620)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_621 = local_t2p_l393_684f42a4bb_10.get()
                                                                                    _stmt_stack[-1].append(value_621)
                                                                                    value_622 = _Cell(value_621)
                                                                                    _stmt_stack[-1].append(value_622)
                                                                                    value_623 = _Cell("state")
                                                                                    _stmt_stack[-1].append(value_623)
                                                                                    value_624 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_622, value_623)
                                                                                    _stmt_stack[-1].append(value_624)
                                                                                    value_625 = _Cell(value_624)
                                                                                    _stmt_stack[-1].append(value_625)
                                                                                    value_626 = _Cell("")
                                                                                    _stmt_stack[-1].append(value_626)
                                                                                    value_627 = _Cell(1.0)
                                                                                    _stmt_stack[-1].append(value_627)
                                                                                    value_628 = _Cell("")
                                                                                    _stmt_stack[-1].append(value_628)
                                                                                    value_629 = _Cell(False)
                                                                                    _stmt_stack[-1].append(value_629)
                                                                                    value_630 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_630)
                                                                                    value_631 = local_t2p_l383_c3ad26a57c_0.get()
                                                                                    _stmt_stack[-1].append(value_631)
                                                                                    value_632 = _Cell(value_631)
                                                                                    _stmt_stack[-1].append(value_632)
                                                                                    value_633 = local_t2p_l384_0b8bfe78f7_1.get()
                                                                                    _stmt_stack[-1].append(value_633)
                                                                                    value_634 = _Cell(value_633)
                                                                                    _stmt_stack[-1].append(value_634)
                                                                                    value_635 = local_t2p_l388_6f31287587_5.get()
                                                                                    _stmt_stack[-1].append(value_635)
                                                                                    value_636 = _Cell(value_635)
                                                                                    _stmt_stack[-1].append(value_636)
                                                                                    def value_637(capture0, capture1, capture2):
                                                                                        def invoke(argument3, argument4, argument5, argument6):
                                                                                            return unit_2f2b66fd17c0.fn____npm_cache_packages_087394cbb9aede56c3_8ffa4bedf2(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                                                                        def clone():
                                                                                            value_638 = capture0.get()
                                                                                            value_639 = _storage._copy_e18b50ad06c684(value_638, True)
                                                                                            value_640 = _Cell(value_639)
                                                                                            value_641 = capture1.get()
                                                                                            value_642 = _Cell(value_641)
                                                                                            value_643 = capture2.get()
                                                                                            value_644 = _Cell(value_643)
                                                                                            return value_637(value_640, value_642, value_644)
                                                                                        return _Function(unit_2f2b66fd17c0.fn____npm_cache_packages_087394cbb9aede56c3_8ffa4bedf2, invoke, clone, state._function_code(unit_2f2b66fd17c0.fn____npm_cache_packages_087394cbb9aede56c3_8ffa4bedf2), (state, capture0, capture1, capture2,))
                                                                                    value_645 = _roots.keep(value_637(value_632, value_634, value_636))
                                                                                    value_646 = _Cell(value_645)
                                                                                    _stmt_stack[-1].append(value_646)
                                                                                    value_647 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_626, value_627, value_628, value_629, value_630, value_646)
                                                                                    _stmt_stack[-1].append(value_647)
                                                                                    value_648 = _Cell(value_647)
                                                                                    _stmt_stack[-1].append(value_648)
                                                                                    value_649 = _roots.keep(_Vector([value_625, value_648], 2))
                                                                                    local_t2p_l432_a407c87dff_649 = _roots.bind(_Cell(value_649))
                                                                                value_651 = _roots.keep(local_t2p_l432_a407c87dff_649)
                                                                                value_652 = value_651
                                                                            value_653 = _Cell(value_652)
                                                                            _stmt_stack[-1].append(value_653)
                                                                            value_654 = _Cell("parseJsonThen")
                                                                            _stmt_stack[-1].append(value_654)
                                                                            value_655 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_655)
                                                                            value_656 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_618, value_620, value_653, value_654, value_655)
                                                                            _stmt_stack[-1].append(value_656)
                                                                            raise _Return(value_656)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_657 = local_t2p_l403_6b35d8057f_153
                                                                    value_658 = value_657 <= 5
                                                                    if value_658:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_659 = _Cell("nextLiftedState")
                                                                                    _stmt_stack[-1].append(value_659)
                                                                                    value_660 = _Cell(False)
                                                                                    _stmt_stack[-1].append(value_660)
                                                                                    value_661 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_659, value_660)
                                                                                    _stmt_stack[-1].append(value_661)
                                                                                    local_t2p_l433_9754cc4ce1_661 = _roots.bind(_Cell(value_661))
                                                                                with _roots.heap.statement_context:
                                                                                    value_663 = _Cell("lastComputedState")
                                                                                    _stmt_stack[-1].append(value_663)
                                                                                    value_664 = _Cell(False)
                                                                                    _stmt_stack[-1].append(value_664)
                                                                                    value_665 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_663, value_664)
                                                                                    _stmt_stack[-1].append(value_665)
                                                                                    local_t2p_l434_82ee72bd7a_665 = _roots.bind(_Cell(value_665))
                                                                                with _roots.heap.statement_context:
                                                                                    value_667 = local_t2p_l393_684f42a4bb_10.get()
                                                                                    _stmt_stack[-1].append(value_667)
                                                                                    value_668 = _Cell(value_667)
                                                                                    _stmt_stack[-1].append(value_668)
                                                                                    value_669 = _Cell("payload")
                                                                                    _stmt_stack[-1].append(value_669)
                                                                                    value_670 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_668, value_669)
                                                                                    _stmt_stack[-1].append(value_670)
                                                                                    value_671 = _Cell(value_670)
                                                                                    _stmt_stack[-1].append(value_671)
                                                                                    value_672 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2(state, value_671)
                                                                                    _stmt_stack[-1].append(value_672)
                                                                                    local_t2p_l435_db9aa165d2_672 = value_672
                                                                                    _roots.scopes[-1].append(local_t2p_l435_db9aa165d2_672)
                                                                                with _roots.heap.statement_context:
                                                                                    value_674 = local_t2p_l433_9754cc4ce1_661.get()
                                                                                    _stmt_stack[-1].append(value_674)
                                                                                    value_675 = _Cell(value_674)
                                                                                    _stmt_stack[-1].append(value_675)
                                                                                    value_676 = local_t2p_l435_db9aa165d2_672
                                                                                    value_677 = _Cell(value_676)
                                                                                    _stmt_stack[-1].append(value_677)
                                                                                    value_678 = _Cell("nextLiftedState")
                                                                                    _stmt_stack[-1].append(value_678)
                                                                                    value_679 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_677, value_678)
                                                                                    _stmt_stack[-1].append(value_679)
                                                                                    value_680 = _Cell(value_679)
                                                                                    _stmt_stack[-1].append(value_680)
                                                                                    value_681 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_675, value_680)
                                                                                with _roots.heap.statement_context:
                                                                                    value_682 = local_t2p_l434_82ee72bd7a_665.get()
                                                                                    _stmt_stack[-1].append(value_682)
                                                                                    value_683 = _Cell(value_682)
                                                                                    _stmt_stack[-1].append(value_683)
                                                                                    def value_684():
                                                                                        nonlocal local_t2p_l396_9ca710b6bd_25, local_t2p_l403_6b35d8057f_153
                                                                                        with _roots.heap.scope_context:
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    with _roots.heap.scope_context:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_685 = local_t2p_l433_9754cc4ce1_661.get()
                                                                                                            _stmt_stack[-1].append(value_685)
                                                                                                            value_686 = _Cell(value_685)
                                                                                                            _stmt_stack[-1].append(value_686)
                                                                                                            value_687 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_686)
                                                                                                            _stmt_stack[-1].append(value_687)
                                                                                                            value_688 = _Cell(value_687)
                                                                                                            _stmt_stack[-1].append(value_688)
                                                                                                            value_689 = _Cell("computedStates")
                                                                                                            _stmt_stack[-1].append(value_689)
                                                                                                            value_690 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_688, value_689)
                                                                                                            _stmt_stack[-1].append(value_690)
                                                                                                            local_t2p_l436_f9299e6a57_690 = value_690
                                                                                                            _roots.scopes[-1].append(local_t2p_l436_f9299e6a57_690)
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_692 = local_t2p_l436_f9299e6a57_690
                                                                                                            value_693 = _Cell(value_692)
                                                                                                            _stmt_stack[-1].append(value_693)
                                                                                                            value_694 = "slice"
                                                                                                            value_695 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_694,))
                                                                                                            _stmt_stack[-1].append(value_695)
                                                                                                            value_696 = _Cell(value_695)
                                                                                                            _stmt_stack[-1].append(value_696)
                                                                                                            value_697 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_693, value_696)
                                                                                                            _stmt_stack[-1].append(value_697)
                                                                                                            local_t2p_l437_889804e607_697 = value_697
                                                                                                            _roots.scopes[-1].append(local_t2p_l437_889804e607_697)
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_699 = local_t2p_l436_f9299e6a57_690
                                                                                                            value_700 = _Cell(value_699)
                                                                                                            _stmt_stack[-1].append(value_700)
                                                                                                            value_701 = local_t2p_l437_889804e607_697
                                                                                                            value_702 = _Cell(value_701)
                                                                                                            _stmt_stack[-1].append(value_702)
                                                                                                            value_703 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_700, value_702)
                                                                                                            _stmt_stack[-1].append(value_703)
                                                                                                            local_t2p_l438_aa2616c465_703 = value_703
                                                                                                            _roots.scopes[-1].append(local_t2p_l438_aa2616c465_703)
                                                                                                        value_705 = local_t2p_l438_aa2616c465_703
                                                                                                        value_706 = _Cell(value_705)
                                                                                                        _stmt_stack[-1].append(value_706)
                                                                                                        value_707 = local_t2p_l436_f9299e6a57_690
                                                                                                        value_708 = _Cell(value_707)
                                                                                                        _stmt_stack[-1].append(value_708)
                                                                                                        value_709 = local_t2p_l437_889804e607_697
                                                                                                        value_710 = _Cell(value_709)
                                                                                                        _stmt_stack[-1].append(value_710)
                                                                                                        with _roots.heap.scope_context:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_711 = 1.0
                                                                                                                value_712 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_711,))
                                                                                                                _stmt_stack[-1].append(value_712)
                                                                                                                value_713 = _Cell(value_712)
                                                                                                                _stmt_stack[-1].append(value_713)
                                                                                                                value_714 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsNegate_156305____a233fc5b99(state, value_713)
                                                                                                                _stmt_stack[-1].append(value_714)
                                                                                                                value_715 = _Cell(value_714)
                                                                                                                _stmt_stack[-1].append(value_715)
                                                                                                                value_716 = _roots.keep(_Vector([value_715], 1))
                                                                                                                local_t2p_l439_3c123da189_716 = _roots.bind(_Cell(value_716))
                                                                                                            value_718 = _roots.keep(local_t2p_l439_3c123da189_716)
                                                                                                            value_719 = value_718
                                                                                                        value_720 = _Cell(value_719)
                                                                                                        _stmt_stack[-1].append(value_720)
                                                                                                        value_721 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_706, value_708, value_710, value_720)
                                                                                                        _stmt_stack[-1].append(value_721)
                                                                                                        value_722 = value_721
                                                                                                    value_723 = _Cell(value_722)
                                                                                                    _stmt_stack[-1].append(value_723)
                                                                                                    value_724 = 0.0
                                                                                                    value_725 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_724,))
                                                                                                    _stmt_stack[-1].append(value_725)
                                                                                                    value_726 = _Cell(value_725)
                                                                                                    _stmt_stack[-1].append(value_726)
                                                                                                    value_727 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_723, value_726)
                                                                                                    _stmt_stack[-1].append(value_727)
                                                                                                    local_t2p_l440_8d797c0d3a_727 = value_727
                                                                                                    _roots.scopes[-1].append(local_t2p_l440_8d797c0d3a_727)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_729 = local_t2p_l394_ee865972b1_14.get()
                                                                                                    _stmt_stack[-1].append(value_729)
                                                                                                    value_730 = _Cell(value_729)
                                                                                                    _stmt_stack[-1].append(value_730)
                                                                                                    value_731 = local_t2p_l440_8d797c0d3a_727
                                                                                                    value_732 = _Cell(value_731)
                                                                                                    _stmt_stack[-1].append(value_732)
                                                                                                    value_733 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_730, value_732)
                                                                                                value_734 = local_t2p_l440_8d797c0d3a_727
                                                                                                value_735 = value_734
                                                                                            value_736 = _roots.keep(value_735)
                                                                                        return value_736
                                                                                    value_737 = _roots.keep(value_684())
                                                                                    value_738 = _Cell(value_737)
                                                                                    _stmt_stack[-1].append(value_738)
                                                                                    value_739 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                                    _stmt_stack[-1].append(value_739)
                                                                                    value_740 = _Cell(value_739)
                                                                                    _stmt_stack[-1].append(value_740)
                                                                                    value_741 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_738, value_740)
                                                                                    value_742 = value_741
                                                                                    value_743 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_742,))
                                                                                    _stmt_stack[-1].append(value_743)
                                                                                    value_744 = _Cell(value_743)
                                                                                    _stmt_stack[-1].append(value_744)
                                                                                    value_745 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_744)
                                                                                    if value_745:
                                                                                        def value_747():
                                                                                            nonlocal local_t2p_l396_9ca710b6bd_25, local_t2p_l403_6b35d8057f_153
                                                                                            with _roots.heap.scope_context:
                                                                                                try:
                                                                                                    value_748 = 0.0
                                                                                                    value_749 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_748,))
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                value_750 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                _stmt_stack[-1].append(value_750)
                                                                                                value_751 = value_750
                                                                                            return value_751
                                                                                        value_752 = _roots.keep(value_747())
                                                                                        value_746 = value_752
                                                                                    else:
                                                                                        value_753 = local_t2p_l394_ee865972b1_14.get()
                                                                                        _stmt_stack[-1].append(value_753)
                                                                                        value_754 = _Cell(value_753)
                                                                                        _stmt_stack[-1].append(value_754)
                                                                                        value_755 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_754)
                                                                                        _stmt_stack[-1].append(value_755)
                                                                                        value_756 = _Cell(value_755)
                                                                                        _stmt_stack[-1].append(value_756)
                                                                                        value_757 = _Cell("state")
                                                                                        _stmt_stack[-1].append(value_757)
                                                                                        value_758 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_756, value_757)
                                                                                        _stmt_stack[-1].append(value_758)
                                                                                        value_746 = value_758
                                                                                    value_759 = _Cell(value_746)
                                                                                    _stmt_stack[-1].append(value_759)
                                                                                    value_760 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_683, value_759)
                                                                                with _roots.heap.statement_context:
                                                                                    value_761 = local_t2p_l434_82ee72bd7a_665.get()
                                                                                    _stmt_stack[-1].append(value_761)
                                                                                    value_762 = _Cell(value_761)
                                                                                    _stmt_stack[-1].append(value_762)
                                                                                    value_763 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_762)
                                                                                    _stmt_stack[-1].append(value_763)
                                                                                    value_764 = _Cell(value_763)
                                                                                    _stmt_stack[-1].append(value_764)
                                                                                    value_765 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_764)
                                                                                    value_766 = not (value_765)
                                                                                    value_767 = value_766
                                                                                    value_768 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_767,))
                                                                                    _stmt_stack[-1].append(value_768)
                                                                                    value_769 = _Cell(value_768)
                                                                                    _stmt_stack[-1].append(value_769)
                                                                                    value_770 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_769)
                                                                                    if value_770:
                                                                                        def value_771():
                                                                                            nonlocal local_t2p_l396_9ca710b6bd_25, local_t2p_l403_6b35d8057f_153
                                                                                            with _roots.heap.statement_context:
                                                                                                value_772 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                _stmt_stack[-1].append(value_772)
                                                                                                raise _Return(value_772)
                                                                                        value_771()
                                                                                    else:
                                                                                        pass
                                                                                with _roots.heap.statement_context:
                                                                                    value_773 = local_t2p_l384_0b8bfe78f7_1.get()
                                                                                    _stmt_stack[-1].append(value_773)
                                                                                    value_774 = _Cell(value_773)
                                                                                    _stmt_stack[-1].append(value_774)
                                                                                    value_775 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_774)
                                                                                    _stmt_stack[-1].append(value_775)
                                                                                    value_776 = _Cell(value_775)
                                                                                    _stmt_stack[-1].append(value_776)
                                                                                    def value_777():
                                                                                        nonlocal local_t2p_l396_9ca710b6bd_25, local_t2p_l403_6b35d8057f_153
                                                                                        with _roots.heap.scope_context:
                                                                                            try:
                                                                                                value_778 = 0.0
                                                                                                value_779 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_778,))
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                            value_780 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                            _stmt_stack[-1].append(value_780)
                                                                                            value_781 = value_780
                                                                                        return value_781
                                                                                    value_782 = _roots.keep(value_777())
                                                                                    value_783 = _Cell(value_782)
                                                                                    _stmt_stack[-1].append(value_783)
                                                                                    value_784 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_776, value_783)
                                                                                    value_785 = value_784
                                                                                    value_786 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_785,))
                                                                                    _stmt_stack[-1].append(value_786)
                                                                                    value_787 = _Cell(value_786)
                                                                                    _stmt_stack[-1].append(value_787)
                                                                                    value_788 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_787)
                                                                                    if value_788:
                                                                                        def value_789():
                                                                                            nonlocal local_t2p_l396_9ca710b6bd_25, local_t2p_l403_6b35d8057f_153
                                                                                            with _roots.heap.statement_context:
                                                                                                value_790 = local_t2p_l388_6f31287587_5.get()
                                                                                                _stmt_stack[-1].append(value_790)
                                                                                                value_791 = _Cell(value_790)
                                                                                                _stmt_stack[-1].append(value_791)
                                                                                                value_792 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_791)
                                                                                                _stmt_stack[-1].append(value_792)
                                                                                                value_793 = _Cell(value_792)
                                                                                                _stmt_stack[-1].append(value_793)
                                                                                                value_794 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                _stmt_stack[-1].append(value_794)
                                                                                                value_795 = _Cell(value_794)
                                                                                                _stmt_stack[-1].append(value_795)
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_796 = local_t2p_l434_82ee72bd7a_665.get()
                                                                                                        _stmt_stack[-1].append(value_796)
                                                                                                        value_797 = _Cell(value_796)
                                                                                                        _stmt_stack[-1].append(value_797)
                                                                                                        value_798 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_797)
                                                                                                        _stmt_stack[-1].append(value_798)
                                                                                                        value_799 = _Cell(value_798)
                                                                                                        _stmt_stack[-1].append(value_799)
                                                                                                        value_800 = _roots.keep(_Vector([value_799], 1))
                                                                                                        local_t2p_l441_8510a59661_800 = _roots.bind(_Cell(value_800))
                                                                                                    value_802 = _roots.keep(local_t2p_l441_8510a59661_800)
                                                                                                    value_803 = value_802
                                                                                                value_804 = _Cell(value_803)
                                                                                                _stmt_stack[-1].append(value_804)
                                                                                                value_805 = _Cell("setStateFromDevtools")
                                                                                                _stmt_stack[-1].append(value_805)
                                                                                                value_806 = _Cell(True)
                                                                                                _stmt_stack[-1].append(value_806)
                                                                                                value_807 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_793, value_795, value_804, value_805, value_806)
                                                                                                _stmt_stack[-1].append(value_807)
                                                                                        value_789()
                                                                                    else:
                                                                                        def value_808():
                                                                                            nonlocal local_t2p_l396_9ca710b6bd_25, local_t2p_l403_6b35d8057f_153
                                                                                            with _roots.heap.statement_context:
                                                                                                value_809 = local_t2p_l388_6f31287587_5.get()
                                                                                                _stmt_stack[-1].append(value_809)
                                                                                                value_810 = _Cell(value_809)
                                                                                                _stmt_stack[-1].append(value_810)
                                                                                                value_811 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_810)
                                                                                                _stmt_stack[-1].append(value_811)
                                                                                                value_812 = _Cell(value_811)
                                                                                                _stmt_stack[-1].append(value_812)
                                                                                                value_813 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                _stmt_stack[-1].append(value_813)
                                                                                                value_814 = _Cell(value_813)
                                                                                                _stmt_stack[-1].append(value_814)
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_815 = local_t2p_l434_82ee72bd7a_665.get()
                                                                                                        _stmt_stack[-1].append(value_815)
                                                                                                        value_816 = _Cell(value_815)
                                                                                                        _stmt_stack[-1].append(value_816)
                                                                                                        value_817 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_816)
                                                                                                        _stmt_stack[-1].append(value_817)
                                                                                                        value_818 = _Cell(value_817)
                                                                                                        _stmt_stack[-1].append(value_818)
                                                                                                        value_819 = local_t2p_l384_0b8bfe78f7_1.get()
                                                                                                        _stmt_stack[-1].append(value_819)
                                                                                                        value_820 = _Cell(value_819)
                                                                                                        _stmt_stack[-1].append(value_820)
                                                                                                        value_821 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_820)
                                                                                                        _stmt_stack[-1].append(value_821)
                                                                                                        value_822 = _Cell(value_821)
                                                                                                        _stmt_stack[-1].append(value_822)
                                                                                                        value_823 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_818, value_822)
                                                                                                        _stmt_stack[-1].append(value_823)
                                                                                                        value_824 = _Cell(value_823)
                                                                                                        _stmt_stack[-1].append(value_824)
                                                                                                        value_825 = _roots.keep(_Vector([value_824], 1))
                                                                                                        local_t2p_l442_981916214f_825 = _roots.bind(_Cell(value_825))
                                                                                                    value_827 = _roots.keep(local_t2p_l442_981916214f_825)
                                                                                                    value_828 = value_827
                                                                                                value_829 = _Cell(value_828)
                                                                                                _stmt_stack[-1].append(value_829)
                                                                                                value_830 = _Cell("setStateFromDevtools")
                                                                                                _stmt_stack[-1].append(value_830)
                                                                                                value_831 = _Cell(True)
                                                                                                _stmt_stack[-1].append(value_831)
                                                                                                value_832 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_812, value_814, value_829, value_830, value_831)
                                                                                                _stmt_stack[-1].append(value_832)
                                                                                        value_808()
                                                                                with _roots.heap.statement_context:
                                                                                    value_833 = local_t2p_l386_24bcf44e94_3.get()
                                                                                    _stmt_stack[-1].append(value_833)
                                                                                    value_834 = _Cell(value_833)
                                                                                    _stmt_stack[-1].append(value_834)
                                                                                    value_835 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_834)
                                                                                    _stmt_stack[-1].append(value_835)
                                                                                    value_836 = _Cell(value_835)
                                                                                    _stmt_stack[-1].append(value_836)
                                                                                    value_837 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                                    _stmt_stack[-1].append(value_837)
                                                                                    value_838 = _Cell(value_837)
                                                                                    _stmt_stack[-1].append(value_838)
                                                                                    value_839 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_836, value_838)
                                                                                    value_840 = value_839
                                                                                    value_841 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_840,))
                                                                                    _stmt_stack[-1].append(value_841)
                                                                                    value_842 = _Cell(value_841)
                                                                                    _stmt_stack[-1].append(value_842)
                                                                                    value_843 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_842)
                                                                                    if value_843:
                                                                                        def value_845():
                                                                                            nonlocal local_t2p_l396_9ca710b6bd_25, local_t2p_l403_6b35d8057f_153
                                                                                            with _roots.heap.scope_context:
                                                                                                try:
                                                                                                    value_846 = 0.0
                                                                                                    value_847 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_846,))
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                value_848 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                _stmt_stack[-1].append(value_848)
                                                                                                value_849 = value_848
                                                                                            return value_849
                                                                                        value_850 = _roots.keep(value_845())
                                                                                        value_844 = value_850
                                                                                    else:
                                                                                        def value_851():
                                                                                            nonlocal local_t2p_l396_9ca710b6bd_25, local_t2p_l403_6b35d8057f_153
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_852 = local_t2p_l386_24bcf44e94_3.get()
                                                                                                    _stmt_stack[-1].append(value_852)
                                                                                                    value_853 = _Cell(value_852)
                                                                                                    _stmt_stack[-1].append(value_853)
                                                                                                    value_854 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_853)
                                                                                                    _stmt_stack[-1].append(value_854)
                                                                                                    local_t2p_l443_7cdff1acde_854 = value_854
                                                                                                    _roots.scopes[-1].append(local_t2p_l443_7cdff1acde_854)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_856 = local_t2p_l443_7cdff1acde_854
                                                                                                    value_857 = _Cell(value_856)
                                                                                                    _stmt_stack[-1].append(value_857)
                                                                                                    value_858 = "send"
                                                                                                    value_859 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_858,))
                                                                                                    _stmt_stack[-1].append(value_859)
                                                                                                    value_860 = _Cell(value_859)
                                                                                                    _stmt_stack[-1].append(value_860)
                                                                                                    value_861 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_857, value_860)
                                                                                                    _stmt_stack[-1].append(value_861)
                                                                                                    local_t2p_l444_0c7325cf67_861 = value_861
                                                                                                    _roots.scopes[-1].append(local_t2p_l444_0c7325cf67_861)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_863 = local_t2p_l443_7cdff1acde_854
                                                                                                    value_864 = _Cell(value_863)
                                                                                                    _stmt_stack[-1].append(value_864)
                                                                                                    value_865 = local_t2p_l444_0c7325cf67_861
                                                                                                    value_866 = _Cell(value_865)
                                                                                                    _stmt_stack[-1].append(value_866)
                                                                                                    value_867 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_864, value_866)
                                                                                                    _stmt_stack[-1].append(value_867)
                                                                                                    local_t2p_l445_8af2c7bced_867 = value_867
                                                                                                    _roots.scopes[-1].append(local_t2p_l445_8af2c7bced_867)
                                                                                                value_869 = local_t2p_l445_8af2c7bced_867
                                                                                                value_870 = _Cell(value_869)
                                                                                                _stmt_stack[-1].append(value_870)
                                                                                                value_871 = local_t2p_l443_7cdff1acde_854
                                                                                                value_872 = _Cell(value_871)
                                                                                                _stmt_stack[-1].append(value_872)
                                                                                                value_873 = local_t2p_l444_0c7325cf67_861
                                                                                                value_874 = _Cell(value_873)
                                                                                                _stmt_stack[-1].append(value_874)
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_875 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                                                        _stmt_stack[-1].append(value_875)
                                                                                                        value_876 = _Cell(value_875)
                                                                                                        _stmt_stack[-1].append(value_876)
                                                                                                        value_877 = local_t2p_l433_9754cc4ce1_661.get()
                                                                                                        _stmt_stack[-1].append(value_877)
                                                                                                        value_878 = _Cell(value_877)
                                                                                                        _stmt_stack[-1].append(value_878)
                                                                                                        value_879 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_878)
                                                                                                        _stmt_stack[-1].append(value_879)
                                                                                                        value_880 = _Cell(value_879)
                                                                                                        _stmt_stack[-1].append(value_880)
                                                                                                        value_881 = _roots.keep(_Vector([value_876, value_880], 2))
                                                                                                        local_t2p_l446_a340583acc_881 = _roots.bind(_Cell(value_881))
                                                                                                    value_883 = _roots.keep(local_t2p_l446_a340583acc_881)
                                                                                                    value_884 = value_883
                                                                                                value_885 = _Cell(value_884)
                                                                                                _stmt_stack[-1].append(value_885)
                                                                                                value_886 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_870, value_872, value_874, value_885)
                                                                                                _stmt_stack[-1].append(value_886)
                                                                                                value_887 = value_886
                                                                                            return value_887
                                                                                        value_888 = _roots.keep(value_851())
                                                                                        value_844 = value_888
                                                                                with _roots.heap.statement_context:
                                                                                    value_889 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                    _stmt_stack[-1].append(value_889)
                                                                                    raise _Return(value_889)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_890 = local_t2p_l403_6b35d8057f_153
                                                                    value_891 = value_890 <= 6
                                                                    if value_891:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_892 = local_t2p_l387_4172b1a838_4.get()
                                                                                        _stmt_stack[-1].append(value_892)
                                                                                        value_893 = _Cell(value_892)
                                                                                        _stmt_stack[-1].append(value_893)
                                                                                        value_894 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_893)
                                                                                        _stmt_stack[-1].append(value_894)
                                                                                        value_895 = _Cell(value_894)
                                                                                        _stmt_stack[-1].append(value_895)
                                                                                        value_896 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_895)
                                                                                        value_897 = not (value_896)
                                                                                        value_898 = value_897
                                                                                        value_899 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_898,))
                                                                                        _stmt_stack[-1].append(value_899)
                                                                                        local_t2p_l447_55e12650b7_899 = value_899
                                                                                        _roots.scopes[-1].append(local_t2p_l447_55e12650b7_899)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_901 = local_t2p_l387_4172b1a838_4.get()
                                                                                        _stmt_stack[-1].append(value_901)
                                                                                        value_902 = _Cell(value_901)
                                                                                        _stmt_stack[-1].append(value_902)
                                                                                        value_903 = local_t2p_l447_55e12650b7_899
                                                                                        value_904 = _Cell(value_903)
                                                                                        _stmt_stack[-1].append(value_904)
                                                                                        value_905 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_902, value_904)
                                                                                    value_906 = local_t2p_l447_55e12650b7_899
                                                                                    value_907 = value_906
                                                                                value_908 = _roots.keep(value_907)
                                                                            raise _Return(value_908)
                                                                    else:
                                                                        pass
                                                            except _Thrown as value_156:
                                                                if value_156.type_key == "_exception_655ba674d43725":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l448_5962b1b3fa_908 = _roots.bind(_Cell(value_156.value))
                                                                else:
                                                                    raise
                                                        except BaseException as value_156:
                                                            value_155 = value_156
                                                        if not isinstance(value_155, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_155):
                                                                    pass
                                                            except BaseException as value_156:
                                                                value_155 = value_156
                                                        if value_155 is not None:
                                                            raise value_155
                                            _stmt_stack.append([])
                                            try:
                                                value_910 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_910)
                                                raise _Return(value_910)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_145()
                                    else:
                                        pass
                            except _Thrown as value_28:
                                if value_28.type_key == "_exception_d210b6e18358e2":
                                    with _roots.heap.scope_context:
                                        local_t2p_l449_a4336b834a_910 = _roots.bind(_Cell(value_28.value))
                                else:
                                    raise
                        except BaseException as value_28:
                            value_27 = value_28
                        if not isinstance(value_27, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_27):
                                    pass
                            except BaseException as value_28:
                                value_27 = value_28
                        if value_27 is not None:
                            raise value_27
            _stmt_stack.append([])
            try:
                value_912 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_912)
                raise _Return(value_912)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_d5c3cbc5c9 = False
def fn____npm_cache_packages_087394cbb9aede56c3_d5c3cbc5c9(state, local_t2p_l530_ba9203539e_0, local_t2p_l531_fc838e851f_1, local_t2p_l532_691e756ac2_2, local_t2p_l533_ecda6dd5e5_3, local_t2p_l534_4bfc2a95c8_4, local_t2p_l535_ce7ac7303c_5):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_d5c3cbc5c9"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_d5c3cbc5c9, unit_b3812b289ee3, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_d5c3cbc5c9:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_8 as unit_b3812b289ee3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_d5c3cbc5c9 = True
    with state._heap.frame(state, (local_t2p_l530_ba9203539e_0, local_t2p_l531_fc838e851f_1, local_t2p_l532_691e756ac2_2, local_t2p_l533_ecda6dd5e5_3, local_t2p_l534_4bfc2a95c8_4, local_t2p_l535_ce7ac7303c_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l530_ba9203539e_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l531_fc838e851f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l535_ce7ac7303c_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l532_691e756ac2_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l533_ecda6dd5e5_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l535_ce7ac7303c_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l535_ce7ac7303c_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l535_ce7ac7303c_5.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(2.0)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_b3812b289ee3.fn____npm_cache_packages_087394cbb9aede56c3_5e9b620d4f(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26, value_31)
                _stmt_stack[-1].append(value_32)
                _roots.operands[0].append(value_32)
                return value_32
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_31fe39d166 = False
def fn____npm_cache_packages_087394cbb9aede56c3_31fe39d166(state, local_t2p_l617_d121c3d9aa_0, local_t2p_l618_d76d2823e2_1, local_t2p_l619_1075a75d17_2, local_t2p_l620_e3a4465859_3, local_t2p_l621_978a7447ec_4, local_t2p_l622_45ac3b43a3_5, local_t2p_l623_9ee99d117b_6):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_31fe39d166"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_31fe39d166, unit_232313f05355, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_963d89728c4c, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_31fe39d166:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_9 as unit_963d89728c4c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_31fe39d166 = True
    with state._heap.frame(state, (local_t2p_l617_d121c3d9aa_0, local_t2p_l618_d76d2823e2_1, local_t2p_l619_1075a75d17_2, local_t2p_l620_e3a4465859_3, local_t2p_l621_978a7447ec_4, local_t2p_l622_45ac3b43a3_5, local_t2p_l623_9ee99d117b_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("origSubscribe")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l624_a8286437f2_10 = value_10
                _roots.scopes[-1].append(local_t2p_l624_a8286437f2_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("initialState")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l625_0c37b66775_14 = value_14
                _roots.scopes[-1].append(local_t2p_l625_0c37b66775_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l624_a8286437f2_10
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l623_9ee99d117b_6.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("subscribe")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_24 = local_t2p_l623_9ee99d117b_6.get()
                        local_t2p_l626_61cc1c48af_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l626_61cc1c48af_24)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_26 = "subscribe"
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                        local_t2p_l627_ec02110cf1_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l627_ec02110cf1_27)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_29 = _Cell("")
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(3.0)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell("")
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(False)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(True)
                            _stmt_stack[-1].append(value_33)
                            value_34 = local_t2p_l623_9ee99d117b_6.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = local_t2p_l624_a8286437f2_10
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            def value_38(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_963d89728c4c.fn____npm_cache_packages_087394cbb9aede56c3_73ebb18138(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_39 = capture0.get()
                                    value_40 = _storage._copy_e18b50ad06c684(value_39, True)
                                    value_41 = _Cell(value_40)
                                    value_42 = capture1.get()
                                    value_43 = _Cell(value_42)
                                    return value_38(value_41, value_43)
                                return _Function(unit_963d89728c4c.fn____npm_cache_packages_087394cbb9aede56c3_73ebb18138, invoke, clone, state._function_code(unit_963d89728c4c.fn____npm_cache_packages_087394cbb9aede56c3_73ebb18138), (state, capture0, capture1,))
                            value_44 = _roots.keep(value_38(value_35, value_37))
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_29, value_30, value_31, value_32, value_33, value_45)
                            _stmt_stack[-1].append(value_46)
                            local_t2p_l628_7e537a3793_46 = value_46
                            _roots.scopes[-1].append(local_t2p_l628_7e537a3793_46)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_48 = local_t2p_l626_61cc1c48af_24
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = local_t2p_l627_ec02110cf1_27
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = local_t2p_l628_7e537a3793_46
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(True)
                            _stmt_stack[-1].append(value_54)
                            value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_49, value_51, value_53, value_54)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_56 = local_t2p_l628_7e537a3793_46
                        value_57 = value_56
                    value_58 = _roots.keep(value_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = local_t2p_l625_0c37b66775_14
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l617_d121c3d9aa_0.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                with _roots.heap.scope_context:
                    try:
                        value_65 = local_t2p_l621_978a7447ec_4.get()
                        value_66 = _Cell(value_65)
                        value_67 = local_t2p_l622_45ac3b43a3_5.get()
                        value_68 = _Cell(value_67)
                        value_69 = local_t2p_l623_9ee99d117b_6.get()
                        value_70 = _Cell(value_69)
                        value_71 = _Vector([value_66, value_68, value_70], 3)
                        local_t2p_l629_84820646ce_71 = _roots.bind(_Cell(value_71))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_73 = _roots.keep(local_t2p_l629_84820646ce_71)
                    value_74 = value_73
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell("fn")
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(True)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_62, value_64, value_75, value_76, value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_60, value_79)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_81 = local_t2p_l625_0c37b66775_14
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82)
                _stmt_stack[-1].append(value_83)
                _roots.operands[0].append(value_83)
                return value_83
            except (_Return, _Thrown) as _stmt_error:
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
                value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_84)
                return value_84
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_425619b863 = False
def fn____npm_cache_packages_087394cbb9aede56c3_425619b863(state, local_t2p_l630_3cf3c6f06c_0, local_t2p_l631_a651988f89_1, local_t2p_l632_8be0073996_2, local_t2p_l633_e0a42c7c9f_3, local_t2p_l634_a026369f9e_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_425619b863"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_425619b863, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_425619b863:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_425619b863 = True
    with state._heap.frame(state, (local_t2p_l630_3cf3c6f06c_0, local_t2p_l631_a651988f89_1, local_t2p_l632_8be0073996_2, local_t2p_l633_e0a42c7c9f_3, local_t2p_l634_a026369f9e_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l630_3cf3c6f06c_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l634_a026369f9e_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l631_a651988f89_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l632_8be0073996_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l634_a026369f9e_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l634_a026369f9e_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l634_a026369f9e_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(2.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = fn____npm_cache_packages_087394cbb9aede56c3_31fe39d166(state, value_7, value_9, value_11, value_13, value_18, value_23, value_28)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_2304b92bea = False
def fn____npm_cache_packages_087394cbb9aede56c3_2304b92bea(state, local_t2p_l757_7ae637eae5_0, local_t2p_l758_dbb6fcd482_1, local_t2p_l759_cb36c8a1f3_2, local_t2p_l760_affd952862_3, local_t2p_l761_f1fa3d661f_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_2304b92bea"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_2304b92bea, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_2304b92bea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_2304b92bea = True
    with state._heap.frame(state, (local_t2p_l757_7ae637eae5_0, local_t2p_l758_dbb6fcd482_1, local_t2p_l759_cb36c8a1f3_2, local_t2p_l760_affd952862_3, local_t2p_l761_f1fa3d661f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_6 = local_t2p_l760_affd952862_3.get()
                _roots.operands[0].append(value_6)
                return value_6
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_7)
                return value_7
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_15ead0d67a = False
def fn____npm_cache_packages_087394cbb9aede56c3_15ead0d67a(state, local_t2p_l783_2669cbf378_0, local_t2p_l784_c1f4f6aa18_1, local_t2p_l785_e1d90031cb_2, local_t2p_l786_6ad99cade3_3, local_t2p_l787_046bc2e8f1_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_15ead0d67a"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_15ead0d67a, unit_8b118f05f99e, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_15ead0d67a:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_5 as unit_8b118f05f99e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_15ead0d67a = True
    with state._heap.frame(state, (local_t2p_l783_2669cbf378_0, local_t2p_l784_c1f4f6aa18_1, local_t2p_l785_e1d90031cb_2, local_t2p_l786_6ad99cade3_3, local_t2p_l787_046bc2e8f1_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l783_2669cbf378_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l787_046bc2e8f1_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l784_c1f4f6aa18_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l785_e1d90031cb_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l786_6ad99cade3_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l787_046bc2e8f1_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_8b118f05f99e.fn____npm_cache_packages_087394cbb9aede56c3_cf47bb85fa(state, value_7, value_9, value_11, value_13, value_15, value_20)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_1b89848fd2 = False
def fn____npm_cache_packages_087394cbb9aede56c3_1b89848fd2(state, local_t2p_l798_4cfe301086_0, local_t2p_l799_63244c57b8_1, local_t2p_l800_01416cdfca_2, local_t2p_l801_04995216b3_3, local_t2p_l802_ff0ab0d4d6_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_1b89848fd2"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_1b89848fd2, unit_8b118f05f99e, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_1b89848fd2:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_5 as unit_8b118f05f99e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_1b89848fd2 = True
    with state._heap.frame(state, (local_t2p_l798_4cfe301086_0, local_t2p_l799_63244c57b8_1, local_t2p_l800_01416cdfca_2, local_t2p_l801_04995216b3_3, local_t2p_l802_ff0ab0d4d6_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l798_4cfe301086_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l802_ff0ab0d4d6_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l799_63244c57b8_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l800_01416cdfca_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l802_ff0ab0d4d6_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_8b118f05f99e.fn____npm_cache_packages_087394cbb9aede56c3_9986e9c2e7(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_7bf4066a3a = False
def fn____npm_cache_packages_087394cbb9aede56c3_7bf4066a3a(state, local_t2p_l814_96e50a172b_0, local_t2p_l815_2b5c5f8886_1, local_t2p_l816_7a38bb7514_2, local_t2p_l817_3c945fe32a_3):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_7bf4066a3a"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_7bf4066a3a, unit_071eec8ac670
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_7bf4066a3a:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_3 as unit_071eec8ac670
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_7bf4066a3a = True
    with state._heap.frame(state, (local_t2p_l814_96e50a172b_0, local_t2p_l815_2b5c5f8886_1, local_t2p_l816_7a38bb7514_2, local_t2p_l817_3c945fe32a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l817_3c945fe32a_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l814_96e50a172b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l815_2b5c5f8886_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_071eec8ac670.fn____npm_cache_packages_087394cbb9aede56c3_71f7234dc4(state, value_6, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            except (_Return, _Thrown) as _stmt_error:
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

def fn____npm_cache_packages_087394cbb9aede56c3_acf3e1ba97(state, local_t2p_l818_9c61db4393_0, local_t2p_l819_ac1b72ef0e_1, local_t2p_l820_155c17c366_2, local_t2p_l821_1fd1a58e33_3):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_acf3e1ba97"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = local_t2p_l821_1fd1a58e33_3.get()
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l818_9c61db4393_0, local_t2p_l819_ac1b72ef0e_1, local_t2p_l820_155c17c366_2, local_t2p_l821_1fd1a58e33_3, _leaf_result))

_linked_fn____npm_cache_packages_087394cbb9aede56c3_d44e1a6104 = False
def fn____npm_cache_packages_087394cbb9aede56c3_d44e1a6104(state, local_t2p_l1166_b1b476dc6f_0, local_t2p_l1167_fd2efa5cf4_1, local_t2p_l1168_3f78e27409_2, local_t2p_l1169_09211bbcc4_3, local_t2p_l1170_35fe6f9258_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_d44e1a6104"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_d44e1a6104, unit_958813c7e5b7
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_d44e1a6104:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_e as unit_958813c7e5b7
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_d44e1a6104 = True
    with state._heap.frame(state, (local_t2p_l1166_b1b476dc6f_0, local_t2p_l1167_fd2efa5cf4_1, local_t2p_l1168_3f78e27409_2, local_t2p_l1169_09211bbcc4_3, local_t2p_l1170_35fe6f9258_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1166_b1b476dc6f_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1170_35fe6f9258_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1167_fd2efa5cf4_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1168_3f78e27409_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_e060c2fed6(state, value_7, value_9, value_11, value_13)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_9dfa2fe53d = False
def fn____npm_cache_packages_087394cbb9aede56c3_9dfa2fe53d(state, local_t2p_l1199_490996e109_0, local_t2p_l1200_450631a926_1, local_t2p_l1201_bfcf2f5176_2, local_t2p_l1202_1dbed34ea7_3, local_t2p_l1203_39f90e2dc3_4, local_t2p_l1204_5d71d4aaad_5):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_9dfa2fe53d"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_9dfa2fe53d, unit_b37e5fdd30c9
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_9dfa2fe53d:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_f as unit_b37e5fdd30c9
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_9dfa2fe53d = True
    with state._heap.frame(state, (local_t2p_l1199_490996e109_0, local_t2p_l1200_450631a926_1, local_t2p_l1201_bfcf2f5176_2, local_t2p_l1202_1dbed34ea7_3, local_t2p_l1203_39f90e2dc3_4, local_t2p_l1204_5d71d4aaad_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1199_490996e109_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1200_450631a926_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1204_5d71d4aaad_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1201_bfcf2f5176_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1202_1dbed34ea7_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_22c6fc1baf(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_997fb7a79f = False
def fn____npm_cache_packages_087394cbb9aede56c3_997fb7a79f(state, local_t2p_l1234_31d2410eb2_0, local_t2p_l1235_32a929953e_1, local_t2p_l1236_b2972e2f1a_2, local_t2p_l1237_51684aa8a9_3, local_t2p_l1238_cfe46f1cdd_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_997fb7a79f"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_997fb7a79f, unit_4d89f1d7a209, unit_a28d0c353178, unit_a3f5c78ce292, unit_b3812b289ee3, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_997fb7a79f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_8 as unit_b3812b289ee3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_997fb7a79f = True
    with state._heap.frame(state, (local_t2p_l1234_31d2410eb2_0, local_t2p_l1235_32a929953e_1, local_t2p_l1236_b2972e2f1a_2, local_t2p_l1237_51684aa8a9_3, local_t2p_l1238_cfe46f1cdd_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l1234_31d2410eb2_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l1239_e2d518f83b_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l1239_e2d518f83b_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l1239_e2d518f83b_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "add"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l1240_56958605a0_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l1240_56958605a0_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l1239_e2d518f83b_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l1240_56958605a0_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l1241_07ee27cf61_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l1241_07ee27cf61_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l1241_07ee27cf61_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l1239_e2d518f83b_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l1240_56958605a0_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        try:
                            value_29 = local_t2p_l1238_cfe46f1cdd_4.get()
                            value_30 = _Cell(value_29)
                            value_31 = _Vector([value_30], 1)
                            local_t2p_l1242_d079ed5c2a_31 = _roots.bind(_Cell(value_31))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_33 = _roots.keep(local_t2p_l1242_d079ed5c2a_31)
                        value_34 = value_33
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = value_36
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = _Cell("")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(0.0)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("")
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(False)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(True)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l1234_31d2410eb2_0.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l1238_cfe46f1cdd_4.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                def value_47(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_b3812b289ee3.fn____npm_cache_packages_087394cbb9aede56c3_80a8b06182(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_48 = capture0.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture1.get()
                        value_51 = _storage._copy_e18b50ad06c684(value_50, True)
                        value_52 = _Cell(value_51)
                        return value_47(value_49, value_52)
                    return _Function(unit_b3812b289ee3.fn____npm_cache_packages_087394cbb9aede56c3_80a8b06182, invoke, clone, state._function_code(unit_b3812b289ee3.fn____npm_cache_packages_087394cbb9aede56c3_80a8b06182), (state, capture0, capture1,))
                value_53 = _roots.keep(value_47(value_44, value_46))
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_38, value_39, value_40, value_41, value_42, value_54)
                _stmt_stack[-1].append(value_55)
                _roots.operands[0].append(value_55)
                return value_55
            except (_Return, _Thrown) as _stmt_error:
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
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_56)
                return value_56
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_c2107c2683 = False
def fn____npm_cache_packages_087394cbb9aede56c3_c2107c2683(state, local_t2p_l1307_19d812566a_0, local_t2p_l1308_189a6aafe6_1, local_t2p_l1309_270e541cf8_2):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_c2107c2683"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_c2107c2683, unit_9cf40e83cb9a
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_c2107c2683:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_c2107c2683 = True
    with state._heap.frame(state, (local_t2p_l1307_19d812566a_0, local_t2p_l1308_189a6aafe6_1, local_t2p_l1309_270e541cf8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("localStorage")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_4, value_5)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_7229196376 = False
def fn____npm_cache_packages_087394cbb9aede56c3_7229196376(state, local_t2p_l1383_af411e62a2_0, local_t2p_l1384_fdd4fd397e_1, local_t2p_l1385_7ba36f6e3a_2, local_t2p_l1386_3afbee3b07_3, local_t2p_l1387_105cce1737_4, local_t2p_l1388_4c3a0f93fa_5):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_7229196376"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_7229196376, unit_5e223c5a54fc, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_7229196376:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_c as unit_5e223c5a54fc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_7229196376 = True
    with state._heap.frame(state, (local_t2p_l1383_af411e62a2_0, local_t2p_l1384_fdd4fd397e_1, local_t2p_l1385_7ba36f6e3a_2, local_t2p_l1386_3afbee3b07_3, local_t2p_l1387_105cce1737_4, local_t2p_l1388_4c3a0f93fa_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1383_af411e62a2_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1384_fdd4fd397e_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1388_4c3a0f93fa_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1385_7ba36f6e3a_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1386_3afbee3b07_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1388_4c3a0f93fa_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l1388_4c3a0f93fa_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_5e223c5a54fc.fn____npm_cache_packages_087394cbb9aede56c3_bc21e7e2cc(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
                _stmt_stack[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_4fe8696004 = False
def fn____npm_cache_packages_087394cbb9aede56c3_4fe8696004(state, local_t2p_l1497_9cb091352b_0, local_t2p_l1498_b2674d39a4_1, local_t2p_l1499_42784488eb_2, local_t2p_l1500_256fbf4309_3, local_t2p_l1501_29f929da22_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_4fe8696004"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_4fe8696004, unit_b3812b289ee3, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_4fe8696004:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_8 as unit_b3812b289ee3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_4fe8696004 = True
    with state._heap.frame(state, (local_t2p_l1497_9cb091352b_0, local_t2p_l1498_b2674d39a4_1, local_t2p_l1499_42784488eb_2, local_t2p_l1500_256fbf4309_3, local_t2p_l1501_29f929da22_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1497_9cb091352b_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1501_29f929da22_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1498_b2674d39a4_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1499_42784488eb_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1501_29f929da22_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_b3812b289ee3.fn____npm_cache_packages_087394cbb9aede56c3_ecb0fa8b7d(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_b4226dd85d = False
def fn____npm_cache_packages_087394cbb9aede56c3_b4226dd85d(state, local_t2p_l1647_caa9f391ae_0, local_t2p_l1648_8c5590b543_1, local_t2p_l1649_35b3f8847f_2, local_t2p_l1650_2056037574_3, local_t2p_l1651_c6cff4643a_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_b4226dd85d"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_b4226dd85d, unit_8b118f05f99e
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_b4226dd85d:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_5 as unit_8b118f05f99e
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_b4226dd85d = True
    with state._heap.frame(state, (local_t2p_l1647_caa9f391ae_0, local_t2p_l1648_8c5590b543_1, local_t2p_l1649_35b3f8847f_2, local_t2p_l1650_2056037574_3, local_t2p_l1651_c6cff4643a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1647_caa9f391ae_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1651_c6cff4643a_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1648_8c5590b543_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1649_35b3f8847f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8b118f05f99e.fn____npm_cache_packages_087394cbb9aede56c3_c43a25cc38(state, value_7, value_9, value_11, value_13)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_eaabc67ddb = False
def fn____npm_cache_packages_087394cbb9aede56c3_eaabc67ddb(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_eaabc67ddb"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_eaabc67ddb, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_eaabc67ddb:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_eaabc67ddb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("persist")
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
