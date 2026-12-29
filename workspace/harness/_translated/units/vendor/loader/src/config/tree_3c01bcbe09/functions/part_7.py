# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_4b97d0ab0b = False
def fn_vendor_loader_src_config_tree_ts_t2p_mod_4b97d0ab0b(state):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_mod_4b97d0ab0b"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_4b97d0ab0b, unit_18fc1bd940ca, unit_4851991deb95, unit_5eff9a3dc39c, unit_74c57addc6ff, unit_8708833b1cd3, unit_8cf71d0a5c1d, unit_f0ba9b9a908a
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_4b97d0ab0b:
        from harness._translated.units.vendor.loader.src import resolve_f377b9ae8f as unit_18fc1bd940ca
        from harness._translated.units.vendor.loader.src.config import group_07bf516404 as unit_4851991deb95
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from harness._translated.units.vendor.loader.src.config import entry_b2658ad0dc as unit_74c57addc6ff
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from harness._translated.units.compiler import vite_external_9aeb8d59b4d483ca6298e9a450fbf37dfd2b4c63990135ab1d040d76314087ec_b397ea5dd3 as unit_8cf71d0a5c1d
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_4b97d0ab0b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
                value_2 = _Cell(value_1)
                value_3 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                value_4 = _Cell(value_3)
                value_5 = state.global_______harness_draftmap_5fe3743e_20261227_9084d1a4bf.get()
                value_6 = _Cell(value_5)
                value_7 = state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b.get()
                value_8 = _Cell(value_7)
                value_9 = state.global_vendor_loader_src_config_group_ts_t2p_mo_0841963b7c.get()
                value_10 = _Cell(value_9)
                value_11 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
                value_12 = _Cell(value_11)
                value_13 = state.global_vendor_loader_src_resolve_ts_t2p_module__b8311084c8.get()
                value_14 = _Cell(value_13)
                value_15 = _Vector([value_2, value_4, value_6, value_8, value_10, value_12, value_14], 7)
                local_t2p_l71_410ee583b3_15 = _roots.bind(_Cell(value_15))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_17 = local_t2p_l71_410ee583b3_15
                _roots.operands[0].append(value_17)
                return value_17
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_6e20e5788a = False
def fn_vendor_loader_src_config_tree_ts_t2p_mod_6e20e5788a(state):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_mod_6e20e5788a"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_6e20e5788a, unit_015e0cf98f5c, unit_285ef597c7ac, unit_3828966b44ff, unit_5f1acd6a945c, unit_76d469c7caf5, unit_ebc3f4144a38
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_6e20e5788a:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_a as unit_015e0cf98f5c
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_8 as unit_285ef597c7ac
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_9 as unit_3828966b44ff
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_2 as unit_76d469c7caf5
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_4 as unit_ebc3f4144a38
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_6e20e5788a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("composeError")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("@deepseek-ai/cordis")
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_mod_ccc68f14a8(state)
                    def clone():
                        return value_3()
                    return _Function(unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_mod_ccc68f14a8, invoke, clone, state._function_code(unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_mod_ccc68f14a8), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("isNonNullable")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("@deepseek-ai/cosmokit")
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke():
                        return unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_mod_f170313c26(state)
                    def clone():
                        return value_10()
                    return _Function(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_mod_f170313c26, invoke, clone, state._function_code(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_mod_f170313c26), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_8, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("default")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("node:url")
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke():
                        return unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_mod_59d647a29e(state)
                    def clone():
                        return value_17()
                    return _Function(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_mod_59d647a29e, invoke, clone, state._function_code(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_mod_59d647a29e), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_15, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("Entry")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("./entry.ts")
                _stmt_stack[-1].append(value_23)
                def value_24():
                    def invoke():
                        return unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_mod_4dd98c63b5(state)
                    def clone():
                        return value_24()
                    return _Function(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_mod_4dd98c63b5, invoke, clone, state._function_code(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_mod_4dd98c63b5), (state, ))
                value_25 = _roots.keep(value_24())
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_22, value_23, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("EntryGroup")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("./group.ts")
                _stmt_stack[-1].append(value_30)
                def value_31():
                    def invoke():
                        return unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_mod_5f136f4d1b(state)
                    def clone():
                        return value_31()
                    return _Function(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_mod_5f136f4d1b, invoke, clone, state._function_code(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_mod_5f136f4d1b), (state, ))
                value_32 = _roots.keep(value_31())
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_29, value_30, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("EntryValidationError")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_37)
                def value_38():
                    def invoke():
                        return unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_mod_164ccc433f(state)
                    def clone():
                        return value_38()
                    return _Function(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_mod_164ccc433f, invoke, clone, state._function_code(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_mod_164ccc433f), (state, ))
                value_39 = _roots.keep(value_38())
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_36, value_37, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("validateOptions")
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_44)
                def value_45():
                    def invoke():
                        return unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_mod_164ccc433f(state)
                    def clone():
                        return value_45()
                    return _Function(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_mod_164ccc433f, invoke, clone, state._function_code(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_mod_164ccc433f), (state, ))
                value_46 = _roots.keep(value_45())
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_43, value_44, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("createResolve")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("../resolve.ts")
                _stmt_stack[-1].append(value_51)
                def value_52():
                    def invoke():
                        return unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_mod_26c5255330(state)
                    def clone():
                        return value_52()
                    return _Function(unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_mod_26c5255330, invoke, clone, state._function_code(unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_mod_26c5255330), (state, ))
                value_53 = _roots.keep(value_52())
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_50, value_51, value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _roots.keep(_Vector([value_7, value_14, value_21, value_28, value_35, value_42, value_49, value_56], 8))
                local_t2p_l73_0c46b7f83c_57 = _roots.bind(_Cell(value_57))
            except (_Return, _Thrown) as _stmt_error:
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
                value_59 = local_t2p_l73_0c46b7f83c_57
                _roots.operands[0].append(value_59)
                return value_59
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_bc42924ce3 = False
def fn_vendor_loader_src_config_tree_ts_t2p_gen_bc42924ce3(state, local_t2p_l99_92f082e013_0, local_t2p_l100_b145b592de_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_gen_bc42924ce3"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_bc42924ce3, unit_11f35dc89608, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_bc42924ce3:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_3 as unit_11f35dc89608
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_bc42924ce3 = True
    with state._heap.frame(state, (local_t2p_l99_92f082e013_0, local_t2p_l100_b145b592de_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l100_b145b592de_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l100_b145b592de_1.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("entry_3582")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("subtree")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l101_11840e347f_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l101_11840e347f_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l101_11840e347f_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "entries"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l102_cfdbf1cea5_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l102_cfdbf1cea5_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l101_11840e347f_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l102_cfdbf1cea5_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l103_c6600a5705_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l103_c6600a5705_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l103_c6600a5705_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l101_11840e347f_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l102_cfdbf1cea5_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = _Vector([], 0)
                            local_t2p_l104_7e36effbcb_32 = _roots.bind(_Cell(value_32))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l104_7e36effbcb_32)
                        value_35 = value_34
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = value_37
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l100_b145b592de_1.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l99_92f082e013_0.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                def value_45(capture0):
                    def invoke(argument1):
                        return unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_gen_5d22fc442e(state, capture0, _Cell(argument1))
                    def clone():
                        value_46 = capture0.get()
                        value_47 = _Cell(value_46)
                        return value_45(value_47)
                    return _Function(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_gen_5d22fc442e, invoke, clone, state._function_code(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_gen_5d22fc442e), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_84bee40ea2 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_84bee40ea2(state, local_t2p_l198_da5bf2b888_0, local_t2p_l199_7c77063e68_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_84bee40ea2"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_84bee40ea2, unit_a28d0c353178, unit_ebc3f4144a38
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_84bee40ea2:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_4 as unit_ebc3f4144a38
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_84bee40ea2 = True
    with state._heap.frame(state, (local_t2p_l198_da5bf2b888_0, local_t2p_l199_7c77063e68_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l199_7c77063e68_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("tasks_4054")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("tasks")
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
                value_9 = local_t2p_l199_7c77063e68_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l198_da5bf2b888_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_asy_28bd37fdb0(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_asy_28bd37fdb0, invoke, clone, state._function_code(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_asy_28bd37fdb0), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_met_916a47c240 = False
def fn_vendor_loader_src_config_tree_ts_t2p_met_916a47c240(state, local_t2p_l258_e93f55970c_0, local_t2p_l259_a965fa378c_1, local_t2p_l260_14554628c3_2):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_met_916a47c240"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_916a47c240, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_916a47c240:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_916a47c240 = True
    with state._heap.frame(state, (local_t2p_l258_e93f55970c_0, local_t2p_l259_a965fa378c_1, local_t2p_l260_14554628c3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("entry")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l261_2cf8e99793_6 = value_6
                _roots.scopes[-1].append(local_t2p_l261_2cf8e99793_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l260_14554628c3_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_9)
                value_11 = not (value_10)
                value_12 = value_11
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_14)
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l259_a965fa378c_1.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell("root")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_17, value_18)
                        _stmt_stack[-1].append(value_19)
                        raise _Return(value_19)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l261_2cf8e99793_6
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                with _roots.heap.scope_context:
                    try:
                        value_22 = local_t2p_l259_a965fa378c_1.get()
                        local_t2p_l262_1a84a42345_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l262_1a84a42345_22)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l262_1a84a42345_22
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = "resolve"
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_25, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l263_8a9df07565_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l263_8a9df07565_29)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l262_1a84a42345_22
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l263_8a9df07565_29
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_32, value_34)
                        _stmt_stack[-1].append(value_35)
                        local_t2p_l264_f5e4a8caf5_35 = value_35
                        _roots.scopes[-1].append(local_t2p_l264_f5e4a8caf5_35)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_37 = local_t2p_l264_f5e4a8caf5_35
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = local_t2p_l262_1a84a42345_22
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = local_t2p_l263_8a9df07565_29
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    with _roots.heap.scope_context:
                        try:
                            value_43 = local_t2p_l260_14554628c3_2.get()
                            value_44 = _Cell(value_43)
                            value_45 = _Vector([value_44], 1)
                            local_t2p_l265_b22032509d_45 = _roots.bind(_Cell(value_45))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_47 = _roots.keep(local_t2p_l265_b22032509d_45)
                        value_48 = value_47
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_38, value_40, value_42, value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = value_50
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_52)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l261_2cf8e99793_6
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("subgroup")
                _stmt_stack[-1].append(value_58)
                value_59 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_57, value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_60)
                value_62 = not (value_61)
                value_63 = value_62
                value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_63,))
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_65)
                if value_66:
                    _stmt_stack.append([])
                    try:
                        value_67 = _Cell("Error")
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(True)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_67, value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_71 = "entry "
                                value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
                                _stmt_stack[-1].append(value_72)
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = local_t2p_l260_14554628c3_2.get()
                                _stmt_stack[-1].append(value_74)
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = " is not a group"
                                value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
                                _stmt_stack[-1].append(value_79)
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_77, value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_73, value_82)
                                _stmt_stack[-1].append(value_83)
                                value_84 = _Cell(value_83)
                                _stmt_stack[-1].append(value_84)
                                value_85 = _roots.keep(_Vector([value_84], 1))
                                local_t2p_l266_fee92970db_85 = _roots.bind(_Cell(value_85))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_87 = _roots.keep(local_t2p_l266_fee92970db_85)
                            value_88 = value_87
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_70, value_89)
                        _stmt_stack[-1].append(value_90)
                        raise _Thrown("_exception_e18b50ad06c684", value_90, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_91 = local_t2p_l261_2cf8e99793_6
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell("subgroup")
                _stmt_stack[-1].append(value_95)
                value_96 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_94, value_95)
                _stmt_stack[-1].append(value_96)
                raise _Return(value_96)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a1a7c3caf7 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_a1a7c3caf7(state, local_t2p_l310_3975a271aa_0, local_t2p_l311_53ad2dc0e0_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_a1a7c3caf7"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a1a7c3caf7, unit_4389df72674e, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a1a7c3caf7:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_c as unit_4389df72674e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a1a7c3caf7 = True
    with state._heap.frame(state, (local_t2p_l310_3975a271aa_0, local_t2p_l311_53ad2dc0e0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l311_53ad2dc0e0_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("issues_5607")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l311_53ad2dc0e0_1.get()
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
                value_11 = local_t2p_l311_53ad2dc0e0_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l310_3975a271aa_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_606e8a7041(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_606e8a7041, invoke, clone, state._function_code(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_606e8a7041), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6588b39ac4 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_6588b39ac4(state, local_t2p_l317_421895d534_0, local_t2p_l318_9016ab678c_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_6588b39ac4"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6588b39ac4, unit_4389df72674e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6588b39ac4:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_c as unit_4389df72674e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6588b39ac4 = True
    with state._heap.frame(state, (local_t2p_l317_421895d534_0, local_t2p_l318_9016ab678c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l318_9016ab678c_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l318_9016ab678c_1.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l319_55f9447d0a_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l319_55f9447d0a_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l319_55f9447d0a_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "resolveGroup"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l320_011cf9de93_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l320_011cf9de93_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l319_55f9447d0a_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l320_011cf9de93_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l321_fbd27d887b_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l321_fbd27d887b_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l321_fbd27d887b_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l319_55f9447d0a_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l320_011cf9de93_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l318_9016ab678c_1.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("parent_5500")
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_29, value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _roots.keep(_Vector([value_32], 1))
                            local_t2p_l322_de35ee4485_33 = _roots.bind(_Cell(value_33))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l322_de35ee4485_33)
                        value_36 = value_35
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = value_38
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l318_9016ab678c_1.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l317_421895d534_0.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                def value_46(capture0):
                    def invoke(argument1):
                        return unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_b53a5ebdab(state, capture0, _Cell(argument1))
                    def clone():
                        value_47 = capture0.get()
                        value_48 = _Cell(value_47)
                        return value_46(value_48)
                    return _Function(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_b53a5ebdab, invoke, clone, state._function_code(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_b53a5ebdab), (state, capture0,))
                value_49 = _roots.keep(value_46(value_45))
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_43, value_50)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b7438c467b = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_b7438c467b(state, local_t2p_l343_a5205c3b57_0, local_t2p_l344_14dfc5db96_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_b7438c467b"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b7438c467b, unit_76d469c7caf5, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b7438c467b:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_2 as unit_76d469c7caf5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b7438c467b = True
    with state._heap.frame(state, (local_t2p_l343_a5205c3b57_0, local_t2p_l344_14dfc5db96_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l344_14dfc5db96_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l344_14dfc5db96_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("@t2:async:5465:5498:parameterInput")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l344_14dfc5db96_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l343_a5205c3b57_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_33e633b987(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_33e633b987, invoke, clone, state._function_code(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_33e633b987), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c639bdd040 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_c639bdd040(state, local_t2p_l376_fb16f85676_0, local_t2p_l377_3c3776ac74_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_c639bdd040"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c639bdd040, unit_1aaeea0ca1e1, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c639bdd040:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_e as unit_1aaeea0ca1e1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c639bdd040 = True
    with state._heap.frame(state, (local_t2p_l376_fb16f85676_0, local_t2p_l377_3c3776ac74_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l377_3c3776ac74_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l377_3c3776ac74_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("task_7660")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l377_3c3776ac74_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l376_fb16f85676_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_e7165ae451(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_e7165ae451, invoke, clone, state._function_code(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_e7165ae451), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a377653d9e = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_a377653d9e(state, local_t2p_l411_d1da75cbbd_0, local_t2p_l412_d6f2a82f83_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_a377653d9e"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a377653d9e, unit_4389df72674e, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a377653d9e:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_c as unit_4389df72674e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a377653d9e = True
    with state._heap.frame(state, (local_t2p_l411_d1da75cbbd_0, local_t2p_l412_d6f2a82f83_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l412_d6f2a82f83_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("task_7660")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l412_d6f2a82f83_1.get()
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
                value_11 = local_t2p_l412_d6f2a82f83_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l411_d1da75cbbd_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_925f96fc46(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_925f96fc46, invoke, clone, state._function_code(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_925f96fc46), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f6c36a79e4 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_f6c36a79e4(state, local_t2p_l581_a21ccbd132_0, local_t2p_l582_9d7e92cd4c_1, local_t2p_l583_86a49d153c_2, local_t2p_l584_57f02854f9_3, local_t2p_l585_ac66cdd81c_4, local_t2p_l586_d888c7611e_5) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_f6c36a79e4"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f6c36a79e4, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f6c36a79e4:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f6c36a79e4 = True
    with state._heap.frame(state, (local_t2p_l581_a21ccbd132_0, local_t2p_l582_9d7e92cd4c_1, local_t2p_l583_86a49d153c_2, local_t2p_l584_57f02854f9_3, local_t2p_l585_ac66cdd81c_4, local_t2p_l586_d888c7611e_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l586_d888c7611e_5.get()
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ace51c24ea = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_ace51c24ea(state, local_t2p_l587_ef53ba7415_0, local_t2p_l588_bc059e6636_1, local_t2p_l589_4a5b73129b_2, local_t2p_l590_c8a82b8591_3, local_t2p_l591_f4ccb114d8_4, local_t2p_l592_8741627745_5) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_ace51c24ea"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ace51c24ea, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ace51c24ea:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ace51c24ea = True
    with state._heap.frame(state, (local_t2p_l587_ef53ba7415_0, local_t2p_l588_bc059e6636_1, local_t2p_l589_4a5b73129b_2, local_t2p_l590_c8a82b8591_3, local_t2p_l591_f4ccb114d8_4, local_t2p_l592_8741627745_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l592_8741627745_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l592_8741627745_5.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_8, value_12)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5698440053 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_5698440053(state, local_t2p_l617_d121c3d9aa_0, local_t2p_l618_d76d2823e2_1, local_t2p_l619_1075a75d17_2, local_t2p_l620_e3a4465859_3, local_t2p_l621_978a7447ec_4, local_t2p_l622_45ac3b43a3_5) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_5698440053"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5698440053, unit_3828966b44ff, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5698440053:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_9 as unit_3828966b44ff
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5698440053 = True
    with state._heap.frame(state, (local_t2p_l617_d121c3d9aa_0, local_t2p_l618_d76d2823e2_1, local_t2p_l619_1075a75d17_2, local_t2p_l620_e3a4465859_3, local_t2p_l621_978a7447ec_4, local_t2p_l622_45ac3b43a3_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l622_45ac3b43a3_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l617_d121c3d9aa_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l618_d76d2823e2_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l619_1075a75d17_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l620_e3a4465859_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l621_978a7447ec_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_asy_f190afd41f(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _storage._copy_e18b50ad06c684(value_20, True)
                        value_22 = _Cell(value_21)
                        value_23 = capture1.get()
                        value_24 = _Cell(value_23)
                        value_25 = capture2.get()
                        value_26 = _Cell(value_25)
                        value_27 = capture3.get()
                        value_28 = _Cell(value_27)
                        value_29 = capture4.get()
                        value_30 = _Cell(value_29)
                        return value_19(value_22, value_24, value_26, value_28, value_30)
                    return _Function(unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_asy_f190afd41f, invoke, clone, state._function_code(unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_asy_f190afd41f), (state, capture0, capture1, capture2, capture3, capture4,))
                value_31 = _roots.keep(value_19(value_10, value_12, value_14, value_16, value_18))
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_32)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0d72cf7d14 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_0d72cf7d14(state, local_t2p_l789_b9b5eeef75_0, local_t2p_l790_c854a6275b_1, local_t2p_l791_77a3dcc44d_2, local_t2p_l792_e80decd9ae_3, local_t2p_l793_344a959441_4, local_t2p_l794_27b0d47a26_5) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_0d72cf7d14"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0d72cf7d14, unit_18fc1bd940ca, unit_232313f05355, unit_3e7029cebb62, unit_5f1acd6a945c, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0d72cf7d14:
        from harness._translated.units.vendor.loader.src import resolve_f377b9ae8f as unit_18fc1bd940ca
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_0 as unit_3e7029cebb62
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0d72cf7d14 = True
    with state._heap.frame(state, (local_t2p_l789_b9b5eeef75_0, local_t2p_l790_c854a6275b_1, local_t2p_l791_77a3dcc44d_2, local_t2p_l792_e80decd9ae_3, local_t2p_l793_344a959441_4, local_t2p_l794_27b0d47a26_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l794_27b0d47a26_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = state.global_vendor_loader_src_resolve_ts_t2p_module__b8311084c8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("createResolve")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("createResolve")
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
                        value_17 = local_t2p_l794_27b0d47a26_5.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell("ctx")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_20, value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("baseUrl")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_23, value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _roots.keep(_Vector([value_26], 1))
                        local_t2p_l795_04ea3e215e_27 = _roots.bind(_Cell(value_27))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l795_04ea3e215e_27)
                    value_30 = value_29
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("createResolve")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_14, value_16, value_31, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_8, value_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l794_27b0d47a26_5.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l789_b9b5eeef75_0.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l790_c854a6275b_1.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l791_77a3dcc44d_2.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l792_e80decd9ae_3.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l793_344a959441_4.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                def value_49(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_bf48bbf464(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_50 = capture0.get()
                        value_51 = _storage._copy_e18b50ad06c684(value_50, True)
                        value_52 = _Cell(value_51)
                        value_53 = capture1.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture2.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture3.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture4.get()
                        value_60 = _Cell(value_59)
                        return value_49(value_52, value_54, value_56, value_58, value_60)
                    return _Function(unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_bf48bbf464, invoke, clone, state._function_code(unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_bf48bbf464), (state, capture0, capture1, capture2, capture3, capture4,))
                value_61 = _roots.keep(value_49(value_40, value_42, value_44, value_46, value_48))
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_38, value_62)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts__initia_3c4e23e9a0 = False
def fn_vendor_loader_src_config_tree_ts__initia_3c4e23e9a0(state) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts__initia_3c4e23e9a0"
    global _linked_fn_vendor_loader_src_config_tree_ts__initia_3c4e23e9a0, unit_b3bec980459e
    if not _linked_fn_vendor_loader_src_config_tree_ts__initia_3c4e23e9a0:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_1 as unit_b3bec980459e
        _linked_fn_vendor_loader_src_config_tree_ts__initia_3c4e23e9a0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts__initia_4b1c67f0a0(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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
