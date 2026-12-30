# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_4a3d7b0315 = False
def fn_vendor_loader_src_config_tree_ts_t2p_gen_4a3d7b0315(state, local_t2p_l120_83e9545801_0, local_t2p_l121_e79894b9e9_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_gen_4a3d7b0315"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_4a3d7b0315, unit_1aaeea0ca1e1, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_4a3d7b0315:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_e as unit_1aaeea0ca1e1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_4a3d7b0315 = True
    with state._heap.frame(state, (local_t2p_l120_83e9545801_0, local_t2p_l121_e79894b9e9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l121_e79894b9e9_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("entry_3582")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("entry")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_4, value_5, value_6, value_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l121_e79894b9e9_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l120_83e9545801_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_gen_6484732609(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_gen_6484732609, invoke, clone, state._function_code(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_gen_6484732609), (state, capture0,))
                value_16 = _roots.keep(value_13(value_12))
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_17)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_bbc10461f8 = False
def fn_vendor_loader_src_config_tree_ts_t2p_cal_bbc10461f8(state, local_t2p_l150_e87f8ce08f_0, local_t2p_l151_9fc4f6207a_1, local_t2p_l152_3241db987f_2, local_t2p_l153_32630c5be0_3, local_t2p_l154_d6377fcd0c_4):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_cal_bbc10461f8"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_bbc10461f8, unit_c5fed1039dd5, unit_e7e08a2a10f5
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_bbc10461f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_f as unit_e7e08a2a10f5
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_bbc10461f8 = True
    with state._heap.frame(state, (local_t2p_l150_e87f8ce08f_0, local_t2p_l151_9fc4f6207a_1, local_t2p_l152_3241db987f_2, local_t2p_l153_32630c5be0_3, local_t2p_l154_d6377fcd0c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l150_e87f8ce08f_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l154_d6377fcd0c_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l151_9fc4f6207a_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l152_3241db987f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l154_d6377fcd0c_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_fn__84b44ee861(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_met_e624c9682f = False
def fn_vendor_loader_src_config_tree_ts_t2p_met_e624c9682f(state, local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_met_e624c9682f"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_e624c9682f, unit_4d89f1d7a209, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_e624c9682f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_e624c9682f = True
    with state._heap.frame(state, (local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3 = _Vector([], 0)
                                        local_t2p_l157_50fb04dc1b_3 = _roots.bind(_Cell(value_3))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_5 = _roots.keep(local_t2p_l157_50fb04dc1b_3)
                                        value_6 = _Cell(value_5)
                                        _stmt_stack[-1].append(value_6)
                                        def value_7():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_8 = local_t2p_l156_cfe87aebb9_1.get()
                                                    local_t2p_l158_d72a5b5a82_8 = value_8
                                                    _roots.scopes[-1].append(local_t2p_l158_d72a5b5a82_8)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_10 = local_t2p_l158_d72a5b5a82_8
                                                    value_11 = _Cell(value_10)
                                                    _stmt_stack[-1].append(value_11)
                                                    value_12 = "entries"
                                                    value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                                                    _stmt_stack[-1].append(value_13)
                                                    value_14 = _Cell(value_13)
                                                    _stmt_stack[-1].append(value_14)
                                                    value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                                                    _stmt_stack[-1].append(value_15)
                                                    local_t2p_l159_6525af1b89_15 = value_15
                                                    _roots.scopes[-1].append(local_t2p_l159_6525af1b89_15)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_17 = local_t2p_l158_d72a5b5a82_8
                                                    value_18 = _Cell(value_17)
                                                    _stmt_stack[-1].append(value_18)
                                                    value_19 = local_t2p_l159_6525af1b89_15
                                                    value_20 = _Cell(value_19)
                                                    _stmt_stack[-1].append(value_20)
                                                    value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                                                    _stmt_stack[-1].append(value_21)
                                                    local_t2p_l160_dba3228c45_21 = value_21
                                                    _roots.scopes[-1].append(local_t2p_l160_dba3228c45_21)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_23 = local_t2p_l160_dba3228c45_21
                                                value_24 = _Cell(value_23)
                                                _stmt_stack[-1].append(value_24)
                                                value_25 = local_t2p_l158_d72a5b5a82_8
                                                value_26 = _Cell(value_25)
                                                _stmt_stack[-1].append(value_26)
                                                value_27 = local_t2p_l159_6525af1b89_15
                                                value_28 = _Cell(value_27)
                                                _stmt_stack[-1].append(value_28)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_29 = _Vector([], 0)
                                                        local_t2p_l161_56399994a4_29 = _roots.bind(_Cell(value_29))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_31 = _roots.keep(local_t2p_l161_56399994a4_29)
                                                    value_32 = value_31
                                                value_33 = _Cell(value_32)
                                                _stmt_stack[-1].append(value_33)
                                                value_34 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_33)
                                                _stmt_stack[-1].append(value_34)
                                                value_35 = value_34
                                            return value_35
                                        value_36 = _roots.keep(value_7())
                                        value_37 = _Cell(value_36)
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_6, value_37)
                                    value_39 = _roots.keep(local_t2p_l157_50fb04dc1b_3)
                                    value_40 = value_39
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_41)
                                _stmt_stack[-1].append(value_42)
                                local_t2p_l162_8080691cd2_42 = value_42
                                _roots.scopes[-1].append(local_t2p_l162_8080691cd2_42)
                            _stmt_stack.append([])
                            try:
                                value_44 = local_t2p_l162_8080691cd2_42
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = "map"
                                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                                _stmt_stack[-1].append(value_47)
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_45, value_48)
                                _stmt_stack[-1].append(value_49)
                                local_t2p_l163_2b47db7f96_49 = value_49
                                _roots.scopes[-1].append(local_t2p_l163_2b47db7f96_49)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_51 = local_t2p_l162_8080691cd2_42
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = local_t2p_l163_2b47db7f96_49
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_52, value_54)
                                _stmt_stack[-1].append(value_55)
                                local_t2p_l164_eedf7b2887_55 = value_55
                                _roots.scopes[-1].append(local_t2p_l164_eedf7b2887_55)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_57 = local_t2p_l164_eedf7b2887_55
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = local_t2p_l162_8080691cd2_42
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = local_t2p_l163_2b47db7f96_49
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_63 = _Cell("")
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell("")
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell(False)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(True)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = local_t2p_l155_a896252f35_0.get()
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    def value_70(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return fn_vendor_loader_src_config_tree_ts_t2p_cal_bbc10461f8(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_71 = capture0.get()
                                            value_72 = _Cell(value_71)
                                            return value_70(value_72)
                                        return _Function(fn_vendor_loader_src_config_tree_ts_t2p_cal_bbc10461f8, invoke, clone, state._function_code(fn_vendor_loader_src_config_tree_ts_t2p_cal_bbc10461f8), (state, capture0,))
                                    value_73 = _roots.keep(value_70(value_69))
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_63, value_64, value_65, value_66, value_67, value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _roots.keep(_Vector([value_76], 1))
                                    local_t2p_l165_e9f40e69ab_77 = _roots.bind(_Cell(value_77))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_79 = _roots.keep(local_t2p_l165_e9f40e69ab_77)
                                value_80 = value_79
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_58, value_60, value_62, value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = value_82
                        local_t2p_l166_17780fbaaa_83 = value_83
                        _roots.scopes[-1].append(local_t2p_l166_17780fbaaa_83)
                    _stmt_stack.append([])
                    try:
                        value_85 = local_t2p_l166_17780fbaaa_83
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = "filter"
                        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_86, value_89)
                        _stmt_stack[-1].append(value_90)
                        local_t2p_l167_539316a31d_90 = value_90
                        _roots.scopes[-1].append(local_t2p_l167_539316a31d_90)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_92 = local_t2p_l166_17780fbaaa_83
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = local_t2p_l167_539316a31d_90
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_93, value_95)
                        _stmt_stack[-1].append(value_96)
                        local_t2p_l168_b0cb593167_96 = value_96
                        _roots.scopes[-1].append(local_t2p_l168_b0cb593167_96)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_98 = local_t2p_l168_b0cb593167_96
                    value_99 = _Cell(value_98)
                    _stmt_stack[-1].append(value_99)
                    value_100 = local_t2p_l166_17780fbaaa_83
                    value_101 = _Cell(value_100)
                    _stmt_stack[-1].append(value_101)
                    value_102 = local_t2p_l167_539316a31d_90
                    value_103 = _Cell(value_102)
                    _stmt_stack[-1].append(value_103)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_104 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = _Cell("isNonNullable")
                            _stmt_stack[-1].append(value_106)
                            value_107 = _Cell("isNonNullable")
                            _stmt_stack[-1].append(value_107)
                            value_108 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_105, value_106, value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = _Cell(value_108)
                            _stmt_stack[-1].append(value_109)
                            value_110 = _roots.keep(_Vector([value_109], 1))
                            local_t2p_l169_cfb1510321_110 = _roots.bind(_Cell(value_110))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_112 = _roots.keep(local_t2p_l169_cfb1510321_110)
                        value_113 = value_112
                    value_114 = _Cell(value_113)
                    _stmt_stack[-1].append(value_114)
                    value_115 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_99, value_101, value_103, value_114)
                    _stmt_stack[-1].append(value_115)
                    value_116 = value_115
                _roots.operands[0].append(value_116)
                return value_116
            try:
                value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_117)
                return value_117
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_282457534b = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_282457534b(state, local_t2p_l294_45012bf809_0, local_t2p_l295_2000fa4f39_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_282457534b"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_282457534b, unit_3828966b44ff, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_282457534b:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_9 as unit_3828966b44ff
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_282457534b = True
    with state._heap.frame(state, (local_t2p_l294_45012bf809_0, local_t2p_l295_2000fa4f39_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l295_2000fa4f39_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("id_5734")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l295_2000fa4f39_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, value_5, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l295_2000fa4f39_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l294_45012bf809_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_asy_7d1e42ebf1(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_asy_7d1e42ebf1, invoke, clone, state._function_code(unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_asy_7d1e42ebf1), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_19)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_82abc09919 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_82abc09919(state, local_t2p_l328_670452ffce_0, local_t2p_l329_66e44cccec_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_82abc09919"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_82abc09919, unit_1aaeea0ca1e1, unit_9cf40e83cb9a, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_82abc09919:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_e as unit_1aaeea0ca1e1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_82abc09919 = True
    with state._heap.frame(state, (local_t2p_l328_670452ffce_0, local_t2p_l329_66e44cccec_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l329_66e44cccec_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("Infinity")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l329_66e44cccec_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l328_670452ffce_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                def value_14(capture0):
                    def invoke(argument1):
                        return unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_2ca95b43f2(state, capture0, _Cell(argument1))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _Cell(value_15)
                        return value_14(value_16)
                    return _Function(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_2ca95b43f2, invoke, clone, state._function_code(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_2ca95b43f2), (state, capture0,))
                value_17 = _roots.keep(value_14(value_13))
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_18)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bc5c43c140 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_bc5c43c140(state, local_t2p_l430_688a88d892_0, local_t2p_l431_a3c7a6ae7b_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_bc5c43c140"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bc5c43c140, unit_7b3fe7ddb961, unit_940be905919c, unit_a28d0c353178, unit_ac73ed8aef22
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bc5c43c140:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_6 as unit_940be905919c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bc5c43c140 = True
    with state._heap.frame(state, (local_t2p_l430_688a88d892_0, local_t2p_l431_a3c7a6ae7b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l431_a3c7a6ae7b_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell("target_6693")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("tree")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("store")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_10, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l432_a407c87dff_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l432_a407c87dff_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l431_a3c7a6ae7b_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("member_7278")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell("options")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("id")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l433_9754cc4ce1_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l433_9754cc4ce1_23)
                    except (_Return, _Thrown) as _stmt_error:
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
                            value_25 = local_t2p_l431_a3c7a6ae7b_1.get()
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell("member_7278")
                            _stmt_stack[-1].append(value_27)
                            value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_26, value_27)
                            _stmt_stack[-1].append(value_28)
                            local_t2p_l434_82ee72bd7a_28 = value_28
                            _roots.scopes[-1].append(local_t2p_l434_82ee72bd7a_28)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_30 = local_t2p_l432_a407c87dff_12
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = local_t2p_l433_9754cc4ce1_23
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = local_t2p_l434_82ee72bd7a_28
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(True)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_31, value_33, value_35, value_36)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = local_t2p_l434_82ee72bd7a_28
                        value_39 = value_38
                    value_40 = _roots.keep(value_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l431_a3c7a6ae7b_1.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l430_688a88d892_0.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                def value_45(capture0):
                    def invoke(argument1):
                        return unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_e6908cdc8e(state, capture0, _Cell(argument1))
                    def clone():
                        value_46 = capture0.get()
                        value_47 = _Cell(value_46)
                        return value_45(value_47)
                    return _Function(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_e6908cdc8e, invoke, clone, state._function_code(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_e6908cdc8e), (state, capture0,))
                value_48 = _roots.keep(value_45(value_44))
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_42, value_49)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_677118a921 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_677118a921(state, local_t2p_l509_30ff9f5cf5_0, local_t2p_l510_f728cb540b_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_677118a921"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_677118a921, unit_76d469c7caf5, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_677118a921:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_2 as unit_76d469c7caf5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_677118a921 = True
    with state._heap.frame(state, (local_t2p_l509_30ff9f5cf5_0, local_t2p_l510_f728cb540b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l510_f728cb540b_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("target_6693")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l510_f728cb540b_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, value_5, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l510_f728cb540b_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l509_30ff9f5cf5_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_c0a5fce888(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_c0a5fce888, invoke, clone, state._function_code(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_c0a5fce888), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_19)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5165b64000 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_5165b64000(state, local_t2p_l544_4bfd037262_0, local_t2p_l545_923cc8f8e1_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_5165b64000"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5165b64000, unit_3d0c4d3b503e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_e7e08a2a10f5
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5165b64000:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_f as unit_e7e08a2a10f5
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5165b64000 = True
    with state._heap.frame(state, (local_t2p_l544_4bfd037262_0, local_t2p_l545_923cc8f8e1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l545_923cc8f8e1_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l546_a6850d7b55_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l546_a6850d7b55_5)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l546_a6850d7b55_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = local_t2p_l545_923cc8f8e1_1.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("entry_6397")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_10, value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("options")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_8, value_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = local_t2p_l546_a6850d7b55_5
                    value_19 = value_18
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l545_923cc8f8e1_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l544_4bfd037262_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                def value_26(capture0):
                    def invoke(argument1):
                        return unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_96015cd607(state, capture0, _Cell(argument1))
                    def clone():
                        value_27 = capture0.get()
                        value_28 = _Cell(value_27)
                        return value_26(value_28)
                    return _Function(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_96015cd607, invoke, clone, state._function_code(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_96015cd607), (state, capture0,))
                value_29 = _roots.keep(value_26(value_25))
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_30)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6dd012dc60 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_6dd012dc60(state, local_t2p_l561_b018810c9d_0, local_t2p_l562_5ff29ab6b7_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_6dd012dc60"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6dd012dc60, unit_11f35dc89608, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6dd012dc60:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_3 as unit_11f35dc89608
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6dd012dc60 = True
    with state._heap.frame(state, (local_t2p_l561_b018810c9d_0, local_t2p_l562_5ff29ab6b7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l562_5ff29ab6b7_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("position_6366")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l562_5ff29ab6b7_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, value_5, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l562_5ff29ab6b7_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l561_b018810c9d_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_1c71646800(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_1c71646800, invoke, clone, state._function_code(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_1c71646800), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_19)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_30a9125f55 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_30a9125f55(state, local_t2p_l772_01e028b4d2_0, local_t2p_l773_25a2d54c13_1, local_t2p_l774_f1bfee5ad1_2, local_t2p_l775_706758f197_3, local_t2p_l776_8a3d472d54_4, local_t2p_l777_73013fae5a_5) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_30a9125f55"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_30a9125f55, unit_285ef597c7ac, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_30a9125f55:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_8 as unit_285ef597c7ac
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_30a9125f55 = True
    with state._heap.frame(state, (local_t2p_l772_01e028b4d2_0, local_t2p_l773_25a2d54c13_1, local_t2p_l774_f1bfee5ad1_2, local_t2p_l775_706758f197_3, local_t2p_l776_8a3d472d54_4, local_t2p_l777_73013fae5a_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l777_73013fae5a_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l773_25a2d54c13_1.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_8, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l777_73013fae5a_5.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l772_01e028b4d2_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l773_25a2d54c13_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l774_f1bfee5ad1_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l775_706758f197_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l776_8a3d472d54_4.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                def value_25(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_601f0edd6e(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_26 = capture0.get()
                        value_27 = _storage._copy_e18b50ad06c684(value_26, True)
                        value_28 = _Cell(value_27)
                        value_29 = capture1.get()
                        value_30 = _Cell(value_29)
                        value_31 = capture2.get()
                        value_32 = _Cell(value_31)
                        value_33 = capture3.get()
                        value_34 = _Cell(value_33)
                        value_35 = capture4.get()
                        value_36 = _Cell(value_35)
                        return value_25(value_28, value_30, value_32, value_34, value_36)
                    return _Function(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_601f0edd6e, invoke, clone, state._function_code(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_601f0edd6e), (state, capture0, capture1, capture2, capture3, capture4,))
                value_37 = _roots.keep(value_25(value_16, value_18, value_20, value_22, value_24))
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_38)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bf48bbf464 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_bf48bbf464(state, local_t2p_l784_c1f4f6aa18_0, local_t2p_l785_e1d90031cb_1, local_t2p_l786_6ad99cade3_2, local_t2p_l787_046bc2e8f1_3, local_t2p_l788_cc7389185a_4, local_t2p_l789_b9b5eeef75_5) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_bf48bbf464"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bf48bbf464, unit_4389df72674e, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bf48bbf464:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_c as unit_4389df72674e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bf48bbf464 = True
    with state._heap.frame(state, (local_t2p_l784_c1f4f6aa18_0, local_t2p_l785_e1d90031cb_1, local_t2p_l786_6ad99cade3_2, local_t2p_l787_046bc2e8f1_3, local_t2p_l788_cc7389185a_4, local_t2p_l789_b9b5eeef75_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l789_b9b5eeef75_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l789_b9b5eeef75_5.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l784_c1f4f6aa18_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l785_e1d90031cb_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l786_6ad99cade3_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l787_046bc2e8f1_3.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l788_cc7389185a_4.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                def value_23(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_2a963d87ff(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_24 = capture0.get()
                        value_25 = _storage._copy_e18b50ad06c684(value_24, True)
                        value_26 = _Cell(value_25)
                        value_27 = capture1.get()
                        value_28 = _Cell(value_27)
                        value_29 = capture2.get()
                        value_30 = _Cell(value_29)
                        value_31 = capture3.get()
                        value_32 = _Cell(value_31)
                        value_33 = capture4.get()
                        value_34 = _Cell(value_33)
                        return value_23(value_26, value_28, value_30, value_32, value_34)
                    return _Function(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_2a963d87ff, invoke, clone, state._function_code(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_2a963d87ff), (state, capture0, capture1, capture2, capture3, capture4,))
                value_35 = _roots.keep(value_23(value_14, value_16, value_18, value_20, value_22))
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_8, value_12, value_36)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_exp_657f01d0b5 = False
def fn_vendor_loader_src_config_tree_ts_t2p_exp_657f01d0b5(state):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_exp_657f01d0b5"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_exp_657f01d0b5, unit_02e8c38ac988
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_exp_657f01d0b5:
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_exp_657f01d0b5 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_loader_src_config_tree_ts_ModuleN_e331663224.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
