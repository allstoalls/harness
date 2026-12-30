# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1617_fcf886e37e = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_1617_fcf886e37e(state, local_t2p_l531_fc838e851f_0, local_t2p_l532_691e756ac2_1, local_t2p_l533_ecda6dd5e5_2, local_t2p_l534_4bfc2a95c8_3, local_t2p_l535_ce7ac7303c_4, local_t2p_l536_9efe786c56_5, local_t2p_l537_b6bbef3564_6):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_1617_fcf886e37e"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1617_fcf886e37e, unit_232313f05355, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1617_fcf886e37e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1617_fcf886e37e = True
    with state._heap.frame(state, (local_t2p_l531_fc838e851f_0, local_t2p_l532_691e756ac2_1, local_t2p_l533_ecda6dd5e5_2, local_t2p_l534_4bfc2a95c8_3, local_t2p_l535_ce7ac7303c_4, local_t2p_l536_9efe786c56_5, local_t2p_l537_b6bbef3564_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l532_691e756ac2_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    try:
                        value_12 = local_t2p_l537_b6bbef3564_6.get()
                        value_13 = _Cell(value_12)
                        value_14 = local_t2p_l533_ecda6dd5e5_2.get()
                        value_15 = value_14
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        value_17 = _Cell(value_16)
                        value_18 = _Vector([value_13, value_17], 2)
                        local_t2p_l538_5b7157ca52_18 = _roots.bind(_Cell(value_18))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l538_5b7157ca52_18)
                    value_21 = value_20
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("filter")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_9, value_11, value_22, value_23, value_24)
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_31ff98de6a = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_17_31ff98de6a(state, local_t2p_l709_b1faa52625_0, local_t2p_l710_4392852b6a_1, local_t2p_l711_e6ca9a797e_2):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_17_31ff98de6a"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_31ff98de6a, unit_abed5a0c2429, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_31ff98de6a:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_5 as unit_abed5a0c2429
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_31ff98de6a = True
    with state._heap.frame(state, (local_t2p_l709_b1faa52625_0, local_t2p_l710_4392852b6a_1, local_t2p_l711_e6ca9a797e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l709_b1faa52625_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l710_4392852b6a_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l711_e6ca9a797e_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_method__d08948fc2a(state, value_5, value_7, value_12)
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_method__2767247523 = False
def fn_vendor_cordis_src_reflect_ts_t2p_method__2767247523(state, local_t2p_l921_7b8cf40a5a_0, local_t2p_l922_ec6882db8b_1, local_t2p_l923_8eaca52f49_2, local_t2p_l924_90476d8159_3):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_method__2767247523"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__2767247523, unit_0318d9b8e7b9, unit_978244ecfe9e, unit_9c1b629d12e9, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__2767247523:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_1 as unit_0318d9b8e7b9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import generator_efec86af95 as unit_9c1b629d12e9
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__2767247523 = True
    with state._heap.frame(state, (local_t2p_l921_7b8cf40a5a_0, local_t2p_l922_ec6882db8b_1, local_t2p_l923_8eaca52f49_2, local_t2p_l924_90476d8159_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("self")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l925_62f5dd8f2e_7 = value_7
                _roots.scopes[-1].append(local_t2p_l925_62f5dd8f2e_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l925_62f5dd8f2e_7
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l922_ec6882db8b_1.get()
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l922_ec6882db8b_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("ctx")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell("fiber")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l926_b296909323_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l926_b296909323_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l926_b296909323_20
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = "effect"
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_23, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l927_7bd715d3ff_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l927_7bd715d3ff_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l926_b296909323_20
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l927_7bd715d3ff_27
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_30, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l928_9ea648a8e3_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l928_9ea648a8e3_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = local_t2p_l928_9ea648a8e3_33
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l926_b296909323_20
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = local_t2p_l927_7bd715d3ff_27
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_41 = _Cell("")
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell("")
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l923_8eaca52f49_2.get()
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = local_t2p_l924_90476d8159_3.get()
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = local_t2p_l925_62f5dd8f2e_7
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l921_7b8cf40a5a_0.get()
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            def value_51(capture0, capture1, capture2, capture3):
                                def invoke(argument4, argument5, argument6):
                                    return unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_generat_75d569ebc8(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_52 = capture0.get()
                                    value_53 = _storage._copy_e18b50ad06c684(value_52, True)
                                    value_54 = _Cell(value_53)
                                    value_55 = capture1.get()
                                    value_56 = _storage._copy_e18b50ad06c684(value_55, True)
                                    value_57 = _Cell(value_56)
                                    value_58 = capture2.get()
                                    value_59 = _Cell(value_58)
                                    value_60 = capture3.get()
                                    value_61 = _Cell(value_60)
                                    return value_51(value_54, value_57, value_59, value_61)
                                return _Function(unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_generat_75d569ebc8, invoke, clone, state._function_code(unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_generat_75d569ebc8), (state, capture0, capture1, capture2, capture3,))
                            value_62 = _roots.keep(value_51(value_44, value_46, value_48, value_50))
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = unit_9c1b629d12e9.fn_t2p_rt_generator_ts_jsGeneratorFunction__23a17afd59(state, value_41, value_42, value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = "ctx.mixin("
                            value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_69 = _Cell("JSON")
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell(True)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_69, value_70)
                                    _stmt_stack[-1].append(value_71)
                                    local_t2p_l929_04d031ed53_71 = value_71
                                    _roots.scopes[-1].append(local_t2p_l929_04d031ed53_71)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_73 = local_t2p_l929_04d031ed53_71
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = "stringify"
                                    value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_74, value_77)
                                    _stmt_stack[-1].append(value_78)
                                    local_t2p_l930_8fc8a77fd2_78 = value_78
                                    _roots.scopes[-1].append(local_t2p_l930_8fc8a77fd2_78)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_80 = local_t2p_l929_04d031ed53_71
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = local_t2p_l930_8fc8a77fd2_78
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_81, value_83)
                                    _stmt_stack[-1].append(value_84)
                                    local_t2p_l931_ee078de018_84 = value_84
                                    _roots.scopes[-1].append(local_t2p_l931_ee078de018_84)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_86 = local_t2p_l931_ee078de018_84
                                value_87 = _Cell(value_86)
                                _stmt_stack[-1].append(value_87)
                                value_88 = local_t2p_l929_04d031ed53_71
                                value_89 = _Cell(value_88)
                                _stmt_stack[-1].append(value_89)
                                value_90 = local_t2p_l930_8fc8a77fd2_78
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                with _roots.heap.scope_context:
                                    try:
                                        value_92 = local_t2p_l923_8eaca52f49_2.get()
                                        value_93 = _Cell(value_92)
                                        value_94 = _Vector([value_93], 1)
                                        local_t2p_l932_91bedf4b7a_94 = _roots.bind(_Cell(value_94))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_96 = _roots.keep(local_t2p_l932_91bedf4b7a_94)
                                    value_97 = value_96
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_87, value_89, value_91, value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = value_99
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = ")"
                            value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
                            _stmt_stack[-1].append(value_105)
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_103, value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_68, value_108)
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = _roots.keep(_Vector([value_65, value_110], 2))
                            local_t2p_l933_33669da8e1_111 = _roots.bind(_Cell(value_111))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_113 = _roots.keep(local_t2p_l933_33669da8e1_111)
                        value_114 = value_113
                    value_115 = _Cell(value_114)
                    _stmt_stack[-1].append(value_115)
                    value_116 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_36, value_38, value_40, value_115)
                    _stmt_stack[-1].append(value_116)
                    value_117 = value_116
                _roots.operands[0].append(value_117)
                return value_117
            except (_Return, _Thrown) as _stmt_error:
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
                value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_118)
                return value_118
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_ReflectServ_320df1a538 = False
def fn_vendor_cordis_src_reflect_ts_ReflectServ_320df1a538(state):
    "Generated function: fn_vendor_cordis_src_reflect_ts_ReflectServ_320df1a538"
    global _linked_fn_vendor_cordis_src_reflect_ts_ReflectServ_320df1a538, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_ReflectServ_320df1a538:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_ReflectServ_320df1a538 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("ReflectService")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(True)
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
