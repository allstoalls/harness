# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_4b97d0ab0b = False
def fn_vendor_loader_src_config_tree_ts_t2p_mod_4b97d0ab0b(state):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_mod_4b97d0ab0b"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_4b97d0ab0b, unit_18fc1bd940ca, unit_4851991deb95, unit_5eff9a3dc39c, unit_74c57addc6ff, unit_8708833b1cd3, unit_f0ba9b9a908a, unit_fed040b8f04d
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_4b97d0ab0b:
        from harness._translated.units.vendor.loader.src import resolve_f377b9ae8f as unit_18fc1bd940ca
        from harness._translated.units.vendor.loader.src.config import group_07bf516404 as unit_4851991deb95
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from harness._translated.units.vendor.loader.src.config import entry_b2658ad0dc as unit_74c57addc6ff
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        from harness._translated.units.compiler import vite_external_9aeb8d59b4d483ca6298e9a450fbf37dfd2b4c63990135ab1d040d76314087ec_c585472cee as unit_fed040b8f04d
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_4b97d0ab0b = True
    try:
        value_1 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = _Cell(value_5)
        value_7 = state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = _Cell(value_7)
        value_9 = state.global_vendor_loader_src_config_group_ts_t2p_mo_0841963b7c
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = _Cell(value_9)
        value_11 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = _Cell(value_11)
        value_13 = state.global_vendor_loader_src_resolve_ts_t2p_module__b8311084c8
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_2, value_4, value_6, value_8, value_10, value_12, value_14], 7)
        local_t2p_l72_8a8b358134_15 = _Cell(value_15)
        value_17 = local_t2p_l72_8a8b358134_15
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_6e20e5788a = False
def fn_vendor_loader_src_config_tree_ts_t2p_mod_6e20e5788a(state):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_mod_6e20e5788a"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_6e20e5788a, unit_015e0cf98f5c, unit_11f35dc89608, unit_3828966b44ff, unit_5f1acd6a945c, unit_76d469c7caf5, unit_ebc3f4144a38
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_6e20e5788a:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_a as unit_015e0cf98f5c
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_3 as unit_11f35dc89608
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_9 as unit_3828966b44ff
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_2 as unit_76d469c7caf5
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_4 as unit_ebc3f4144a38
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_6e20e5788a = True
    try:
        def value_1():
            def invoke():
                return unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_mod_ccc68f14a8(state)
            def clone():
                return value_1()
            return _Function(unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_mod_ccc68f14a8, invoke, clone, state._function_code(unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_mod_ccc68f14a8), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "composeError", "@deepseek-ai/cordis", value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_mod_f170313c26(state)
            def clone():
                return value_5()
            return _Function(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_mod_f170313c26, invoke, clone, state._function_code(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_mod_f170313c26), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "isNonNullable", "@deepseek-ai/cosmokit", value_6, True)
        value_8 = _Cell(value_7)
        def value_9():
            def invoke():
                return unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_mod_6bf109c3a9(state)
            def clone():
                return value_9()
            return _Function(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_mod_6bf109c3a9, invoke, clone, state._function_code(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_mod_6bf109c3a9), (state, ))
        value_10 = value_9()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "default", "node:url", value_10, True)
        value_12 = _Cell(value_11)
        def value_13():
            def invoke():
                return unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_mod_4dd98c63b5(state)
            def clone():
                return value_13()
            return _Function(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_mod_4dd98c63b5, invoke, clone, state._function_code(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_mod_4dd98c63b5), (state, ))
        value_14 = value_13()
        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "Entry", "./entry.ts", value_14, True)
        value_16 = _Cell(value_15)
        def value_17():
            def invoke():
                return unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_mod_5f136f4d1b(state)
            def clone():
                return value_17()
            return _Function(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_mod_5f136f4d1b, invoke, clone, state._function_code(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_mod_5f136f4d1b), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "EntryGroup", "./group.ts", value_18, True)
        value_20 = _Cell(value_19)
        def value_21():
            def invoke():
                return unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_mod_164ccc433f(state)
            def clone():
                return value_21()
            return _Function(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_mod_164ccc433f, invoke, clone, state._function_code(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_mod_164ccc433f), (state, ))
        value_22 = value_21()
        value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "EntryValidationError", "./utils.ts", value_22, True)
        value_24 = _Cell(value_23)
        def value_25():
            def invoke():
                return unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_mod_164ccc433f(state)
            def clone():
                return value_25()
            return _Function(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_mod_164ccc433f, invoke, clone, state._function_code(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_mod_164ccc433f), (state, ))
        value_26 = value_25()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "validateOptions", "./utils.ts", value_26, True)
        value_28 = _Cell(value_27)
        def value_29():
            def invoke():
                return unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_mod_26c5255330(state)
            def clone():
                return value_29()
            return _Function(unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_mod_26c5255330, invoke, clone, state._function_code(unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_mod_26c5255330), (state, ))
        value_30 = value_29()
        value_31 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "createResolve", "../resolve.ts", value_30, True)
        value_32 = _Cell(value_31)
        value_33 = _Vector([value_4, value_8, value_12, value_16, value_20, value_24, value_28, value_32], 8)
        local_t2p_l74_dfd2936577_33 = _Cell(value_33)
        value_35 = local_t2p_l74_dfd2936577_33
        return value_35
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_bc42924ce3 = False
def fn_vendor_loader_src_config_tree_ts_t2p_gen_bc42924ce3(state, local_t2p_l100_b145b592de_0, local_t2p_l101_11840e347f_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_gen_bc42924ce3"
    if not _by_value:
        local_t2p_l100_b145b592de_0 = local_t2p_l100_b145b592de_0._value if not local_t2p_l100_b145b592de_0._state else local_t2p_l100_b145b592de_0.get()
        local_t2p_l101_11840e347f_1 = local_t2p_l101_11840e347f_1._value if not local_t2p_l101_11840e347f_1._state else local_t2p_l101_11840e347f_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_bc42924ce3, unit_11f35dc89608, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_bc42924ce3:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_3 as unit_11f35dc89608
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_bc42924ce3 = True
    try:
        value_3 = local_t2p_l101_11840e347f_1
        value_4 = local_t2p_l101_11840e347f_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "entry_3582", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "subtree", True)
        local_t2p_l102_cfdbf1cea5_6 = value_6
        value_8 = local_t2p_l102_cfdbf1cea5_6
        value_9 = "entries"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l103_c6600a5705_11 = value_11
        value_13 = local_t2p_l102_cfdbf1cea5_6
        value_14 = local_t2p_l103_c6600a5705_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l104_7e36effbcb_15 = value_15
        value_17 = local_t2p_l104_7e36effbcb_15
        value_18 = local_t2p_l102_cfdbf1cea5_6
        value_19 = local_t2p_l103_c6600a5705_11
        value_20 = _Vector([], 0)
        local_t2p_l105_94afa48e74_20 = _Cell(value_20)
        value_22 = local_t2p_l105_94afa48e74_20
        value_23 = value_22
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_23, True)
        value_25 = value_24
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_25, True)
        value_27 = local_t2p_l101_11840e347f_1
        value_28 = local_t2p_l100_b145b592de_0
        value_29 = _Cell(value_28)
        def value_30(capture0):
            def invoke(argument1):
                return unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_gen_5d22fc442e(state, capture0, _Cell(argument1))
            def clone():
                value_31 = capture0._value if not capture0._state else capture0.get()
                value_32 = _Cell(value_31)
                return value_30(value_32)
            return _Function(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_gen_5d22fc442e, invoke, clone, state._function_code(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_gen_5d22fc442e), (state, capture0,))
        value_33 = value_30(value_29)
        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_27, value_33, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_84bee40ea2 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_84bee40ea2(state, local_t2p_l199_7c77063e68_0, local_t2p_l200_41909c15b8_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_84bee40ea2"
    if not _by_value:
        local_t2p_l199_7c77063e68_0 = local_t2p_l199_7c77063e68_0._value if not local_t2p_l199_7c77063e68_0._state else local_t2p_l199_7c77063e68_0.get()
        local_t2p_l200_41909c15b8_1 = local_t2p_l200_41909c15b8_1._value if not local_t2p_l200_41909c15b8_1._state else local_t2p_l200_41909c15b8_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_84bee40ea2, unit_a28d0c353178, unit_ebc3f4144a38
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_84bee40ea2:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_4 as unit_ebc3f4144a38
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_84bee40ea2 = True
    try:
        value_3 = local_t2p_l200_41909c15b8_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "tasks_4054", "tasks", False, True)
        value_5 = local_t2p_l200_41909c15b8_1
        value_6 = local_t2p_l199_7c77063e68_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_asy_28bd37fdb0(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_asy_28bd37fdb0, invoke, clone, state._function_code(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_asy_28bd37fdb0), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_met_916a47c240 = False
def fn_vendor_loader_src_config_tree_ts_t2p_met_916a47c240(state, local_t2p_l259_a965fa378c_0, local_t2p_l260_14554628c3_1, local_t2p_l261_2cf8e99793_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_met_916a47c240"
    if not _by_value:
        local_t2p_l260_14554628c3_1 = local_t2p_l260_14554628c3_1._value if not local_t2p_l260_14554628c3_1._state else local_t2p_l260_14554628c3_1.get()
        local_t2p_l261_2cf8e99793_2 = local_t2p_l261_2cf8e99793_2._value if not local_t2p_l261_2cf8e99793_2._state else local_t2p_l261_2cf8e99793_2.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_916a47c240, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_916a47c240:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_916a47c240 = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "entry", False, True)
        local_t2p_l262_1a84a42345_4 = value_4
        value_6 = local_t2p_l261_2cf8e99793_2
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        value_8 = not (value_7)
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_10, True)
        if value_11:
            value_12 = local_t2p_l260_14554628c3_1
            value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "root", True)
            raise _Return(value_13)
        else:
            pass
        value_14 = local_t2p_l262_1a84a42345_4
        value_15 = local_t2p_l260_14554628c3_1
        local_t2p_l263_8a9df07565_15 = value_15
        value_17 = local_t2p_l263_8a9df07565_15
        value_18 = "resolve"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_17, value_19, True)
        local_t2p_l264_f5e4a8caf5_20 = value_20
        value_22 = local_t2p_l263_8a9df07565_15
        value_23 = local_t2p_l264_f5e4a8caf5_20
        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_22, value_23, True)
        local_t2p_l265_b22032509d_24 = value_24
        value_26 = local_t2p_l265_b22032509d_24
        value_27 = local_t2p_l263_8a9df07565_15
        value_28 = local_t2p_l264_f5e4a8caf5_20
        value_29 = local_t2p_l261_2cf8e99793_2
        value_30 = _Cell(value_29)
        value_31 = _Vector([value_30], 1)
        local_t2p_l266_fee92970db_31 = _Cell(value_31)
        value_33 = local_t2p_l266_fee92970db_31
        value_34 = value_33
        value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_26, value_27, value_28, value_34, True)
        value_36 = value_35
        value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_36, True)
        value_38 = local_t2p_l262_1a84a42345_4
        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38, True)
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "subgroup", True)
        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_40, True)
        value_42 = not (value_41)
        value_43 = value_42
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_43,))
        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_44, True)
        if value_45:
            value_46 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_47 = "entry "
            value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
            value_49 = local_t2p_l261_2cf8e99793_2
            value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_49, True)
            value_51 = " is not a group"
            value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
            value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_50, value_52, True)
            value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_48, value_53, True)
            value_55 = _Cell(value_54)
            value_56 = _Vector([value_55], 1)
            local_t2p_l267_652bd99482_56 = _Cell(value_56)
            value_58 = local_t2p_l267_652bd99482_56
            value_59 = value_58
            value_60 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_46, value_59, True)
            raise _Thrown("_exception_e18b50ad06c684", value_60, True)
        else:
            pass
        value_61 = local_t2p_l262_1a84a42345_4
        value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_61, True)
        value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_62, "subgroup", True)
        raise _Return(value_63)
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_64)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a1a7c3caf7 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_a1a7c3caf7(state, local_t2p_l311_53ad2dc0e0_0, local_t2p_l312_ab6f8b126c_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_a1a7c3caf7"
    if not _by_value:
        local_t2p_l311_53ad2dc0e0_0 = local_t2p_l311_53ad2dc0e0_0._value if not local_t2p_l311_53ad2dc0e0_0._state else local_t2p_l311_53ad2dc0e0_0.get()
        local_t2p_l312_ab6f8b126c_1 = local_t2p_l312_ab6f8b126c_1._value if not local_t2p_l312_ab6f8b126c_1._state else local_t2p_l312_ab6f8b126c_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a1a7c3caf7, unit_4389df72674e, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a1a7c3caf7:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_c as unit_4389df72674e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a1a7c3caf7 = True
    try:
        value_3 = local_t2p_l312_ab6f8b126c_1
        value_4 = local_t2p_l312_ab6f8b126c_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "issues_5607", value_5, True)
        value_7 = local_t2p_l312_ab6f8b126c_1
        value_8 = local_t2p_l311_53ad2dc0e0_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_606e8a7041(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_606e8a7041, invoke, clone, state._function_code(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_606e8a7041), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6588b39ac4 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_6588b39ac4(state, local_t2p_l318_9016ab678c_0, local_t2p_l319_55f9447d0a_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_6588b39ac4"
    if not _by_value:
        local_t2p_l318_9016ab678c_0 = local_t2p_l318_9016ab678c_0._value if not local_t2p_l318_9016ab678c_0._state else local_t2p_l318_9016ab678c_0.get()
        local_t2p_l319_55f9447d0a_1 = local_t2p_l319_55f9447d0a_1._value if not local_t2p_l319_55f9447d0a_1._state else local_t2p_l319_55f9447d0a_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6588b39ac4, unit_4389df72674e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6588b39ac4:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_c as unit_4389df72674e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6588b39ac4 = True
    try:
        value_3 = local_t2p_l319_55f9447d0a_1
        value_4 = local_t2p_l319_55f9447d0a_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        local_t2p_l320_011cf9de93_5 = value_5
        value_7 = local_t2p_l320_011cf9de93_5
        value_8 = "resolveGroup"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l321_fbd27d887b_10 = value_10
        value_12 = local_t2p_l320_011cf9de93_5
        value_13 = local_t2p_l321_fbd27d887b_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l322_de35ee4485_14 = value_14
        value_16 = local_t2p_l322_de35ee4485_14
        value_17 = local_t2p_l320_011cf9de93_5
        value_18 = local_t2p_l321_fbd27d887b_10
        value_19 = local_t2p_l319_55f9447d0a_1
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_19, "parent_5500", True)
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l323_ed570822ba_22 = _Cell(value_22)
        value_24 = local_t2p_l323_ed570822ba_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_25, True)
        value_27 = value_26
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_27, True)
        value_29 = local_t2p_l319_55f9447d0a_1
        value_30 = local_t2p_l318_9016ab678c_0
        value_31 = _Cell(value_30)
        def value_32(capture0):
            def invoke(argument1):
                return unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_b53a5ebdab(state, capture0, _Cell(argument1))
            def clone():
                value_33 = capture0._value if not capture0._state else capture0.get()
                value_34 = _Cell(value_33)
                return value_32(value_34)
            return _Function(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_b53a5ebdab, invoke, clone, state._function_code(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_b53a5ebdab), (state, capture0,))
        value_35 = value_32(value_31)
        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_29, value_35, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b7438c467b = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_b7438c467b(state, local_t2p_l344_14dfc5db96_0, local_t2p_l345_3f7dd99a61_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_b7438c467b"
    if not _by_value:
        local_t2p_l344_14dfc5db96_0 = local_t2p_l344_14dfc5db96_0._value if not local_t2p_l344_14dfc5db96_0._state else local_t2p_l344_14dfc5db96_0.get()
        local_t2p_l345_3f7dd99a61_1 = local_t2p_l345_3f7dd99a61_1._value if not local_t2p_l345_3f7dd99a61_1._state else local_t2p_l345_3f7dd99a61_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b7438c467b, unit_76d469c7caf5, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b7438c467b:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_2 as unit_76d469c7caf5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b7438c467b = True
    try:
        value_3 = local_t2p_l345_3f7dd99a61_1
        value_4 = local_t2p_l345_3f7dd99a61_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:5465:5498:parameterInput", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l345_3f7dd99a61_1
        value_8 = local_t2p_l344_14dfc5db96_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_33e633b987(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_33e633b987, invoke, clone, state._function_code(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_33e633b987), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c639bdd040 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_c639bdd040(state, local_t2p_l377_3c3776ac74_0, local_t2p_l378_4cbf8bf8ea_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_c639bdd040"
    if not _by_value:
        local_t2p_l377_3c3776ac74_0 = local_t2p_l377_3c3776ac74_0._value if not local_t2p_l377_3c3776ac74_0._state else local_t2p_l377_3c3776ac74_0.get()
        local_t2p_l378_4cbf8bf8ea_1 = local_t2p_l378_4cbf8bf8ea_1._value if not local_t2p_l378_4cbf8bf8ea_1._state else local_t2p_l378_4cbf8bf8ea_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c639bdd040, unit_1aaeea0ca1e1, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c639bdd040:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_e as unit_1aaeea0ca1e1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c639bdd040 = True
    try:
        value_3 = local_t2p_l378_4cbf8bf8ea_1
        value_4 = local_t2p_l378_4cbf8bf8ea_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "task_7660", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l378_4cbf8bf8ea_1
        value_8 = local_t2p_l377_3c3776ac74_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_e7165ae451(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_e7165ae451, invoke, clone, state._function_code(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_e7165ae451), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a377653d9e = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_a377653d9e(state, local_t2p_l412_d6f2a82f83_0, local_t2p_l413_db0194291d_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_a377653d9e"
    if not _by_value:
        local_t2p_l412_d6f2a82f83_0 = local_t2p_l412_d6f2a82f83_0._value if not local_t2p_l412_d6f2a82f83_0._state else local_t2p_l412_d6f2a82f83_0.get()
        local_t2p_l413_db0194291d_1 = local_t2p_l413_db0194291d_1._value if not local_t2p_l413_db0194291d_1._state else local_t2p_l413_db0194291d_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a377653d9e, unit_4389df72674e, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a377653d9e:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_c as unit_4389df72674e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a377653d9e = True
    try:
        value_3 = local_t2p_l413_db0194291d_1
        value_4 = local_t2p_l413_db0194291d_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "task_7660", value_5, True)
        value_7 = local_t2p_l413_db0194291d_1
        value_8 = local_t2p_l412_d6f2a82f83_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_925f96fc46(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_925f96fc46, invoke, clone, state._function_code(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_925f96fc46), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f6c36a79e4 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_f6c36a79e4(state, local_t2p_l582_9d7e92cd4c_0, local_t2p_l583_86a49d153c_1, local_t2p_l584_57f02854f9_2, local_t2p_l585_ac66cdd81c_3, local_t2p_l586_d888c7611e_4, local_t2p_l587_ef53ba7415_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_f6c36a79e4"
    if not _by_value:
        local_t2p_l587_ef53ba7415_5 = local_t2p_l587_ef53ba7415_5._value if not local_t2p_l587_ef53ba7415_5._state else local_t2p_l587_ef53ba7415_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f6c36a79e4, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f6c36a79e4:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f6c36a79e4 = True
    try:
        value_7 = local_t2p_l587_ef53ba7415_5
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_7, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ace51c24ea = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_ace51c24ea(state, local_t2p_l588_bc059e6636_0, local_t2p_l589_4a5b73129b_1, local_t2p_l590_c8a82b8591_2, local_t2p_l591_f4ccb114d8_3, local_t2p_l592_8741627745_4, local_t2p_l593_49880a0aff_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_ace51c24ea"
    if not _by_value:
        local_t2p_l593_49880a0aff_5 = local_t2p_l593_49880a0aff_5._value if not local_t2p_l593_49880a0aff_5._state else local_t2p_l593_49880a0aff_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ace51c24ea, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ace51c24ea:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ace51c24ea = True
    try:
        value_7 = local_t2p_l593_49880a0aff_5
        value_8 = local_t2p_l593_49880a0aff_5
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8, True)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_7, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5698440053 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_5698440053(state, local_t2p_l618_d76d2823e2_0, local_t2p_l619_1075a75d17_1, local_t2p_l620_e3a4465859_2, local_t2p_l621_978a7447ec_3, local_t2p_l622_45ac3b43a3_4, local_t2p_l623_9ee99d117b_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_5698440053"
    if not _by_value:
        local_t2p_l618_d76d2823e2_0 = local_t2p_l618_d76d2823e2_0._value if not local_t2p_l618_d76d2823e2_0._state else local_t2p_l618_d76d2823e2_0.get()
        local_t2p_l619_1075a75d17_1 = local_t2p_l619_1075a75d17_1._value if not local_t2p_l619_1075a75d17_1._state else local_t2p_l619_1075a75d17_1.get()
        local_t2p_l620_e3a4465859_2 = local_t2p_l620_e3a4465859_2._value if not local_t2p_l620_e3a4465859_2._state else local_t2p_l620_e3a4465859_2.get()
        local_t2p_l621_978a7447ec_3 = local_t2p_l621_978a7447ec_3._value if not local_t2p_l621_978a7447ec_3._state else local_t2p_l621_978a7447ec_3.get()
        local_t2p_l622_45ac3b43a3_4 = local_t2p_l622_45ac3b43a3_4._value if not local_t2p_l622_45ac3b43a3_4._state else local_t2p_l622_45ac3b43a3_4.get()
        local_t2p_l623_9ee99d117b_5 = local_t2p_l623_9ee99d117b_5._value if not local_t2p_l623_9ee99d117b_5._state else local_t2p_l623_9ee99d117b_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5698440053, unit_3828966b44ff, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5698440053:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_9 as unit_3828966b44ff
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5698440053 = True
    try:
        value_7 = local_t2p_l623_9ee99d117b_5
        value_8 = local_t2p_l618_d76d2823e2_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l619_1075a75d17_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l620_e3a4465859_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l621_978a7447ec_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l622_45ac3b43a3_4
        value_17 = _Cell(value_16)
        def value_18(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_asy_f190afd41f(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_19 = capture0._value if not capture0._state else capture0.get()
                value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                value_21 = _Cell(value_20)
                value_22 = capture1._value if not capture1._state else capture1.get()
                value_23 = _Cell(value_22)
                value_24 = capture2._value if not capture2._state else capture2.get()
                value_25 = _Cell(value_24)
                value_26 = capture3._value if not capture3._state else capture3.get()
                value_27 = _Cell(value_26)
                value_28 = capture4._value if not capture4._state else capture4.get()
                value_29 = _Cell(value_28)
                return value_18(value_21, value_23, value_25, value_27, value_29)
            return _Function(unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_asy_f190afd41f, invoke, clone, state._function_code(unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_asy_f190afd41f), (state, capture0, capture1, capture2, capture3, capture4,))
        value_30 = value_18(value_9, value_11, value_13, value_15, value_17)
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_30, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0d72cf7d14 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_0d72cf7d14(state, local_t2p_l790_c854a6275b_0, local_t2p_l791_77a3dcc44d_1, local_t2p_l792_e80decd9ae_2, local_t2p_l793_344a959441_3, local_t2p_l794_27b0d47a26_4, local_t2p_l795_04ea3e215e_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_0d72cf7d14"
    if not _by_value:
        local_t2p_l790_c854a6275b_0 = local_t2p_l790_c854a6275b_0._value if not local_t2p_l790_c854a6275b_0._state else local_t2p_l790_c854a6275b_0.get()
        local_t2p_l791_77a3dcc44d_1 = local_t2p_l791_77a3dcc44d_1._value if not local_t2p_l791_77a3dcc44d_1._state else local_t2p_l791_77a3dcc44d_1.get()
        local_t2p_l792_e80decd9ae_2 = local_t2p_l792_e80decd9ae_2._value if not local_t2p_l792_e80decd9ae_2._state else local_t2p_l792_e80decd9ae_2.get()
        local_t2p_l793_344a959441_3 = local_t2p_l793_344a959441_3._value if not local_t2p_l793_344a959441_3._state else local_t2p_l793_344a959441_3.get()
        local_t2p_l794_27b0d47a26_4 = local_t2p_l794_27b0d47a26_4._value if not local_t2p_l794_27b0d47a26_4._state else local_t2p_l794_27b0d47a26_4.get()
        local_t2p_l795_04ea3e215e_5 = local_t2p_l795_04ea3e215e_5._value if not local_t2p_l795_04ea3e215e_5._state else local_t2p_l795_04ea3e215e_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0d72cf7d14, unit_18fc1bd940ca, unit_3e7029cebb62, unit_5f1acd6a945c, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0d72cf7d14:
        from harness._translated.units.vendor.loader.src import resolve_f377b9ae8f as unit_18fc1bd940ca
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_0 as unit_3e7029cebb62
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0d72cf7d14 = True
    try:
        value_7 = local_t2p_l795_04ea3e215e_5
        value_8 = state.global_vendor_loader_src_resolve_ts_t2p_module__b8311084c8
        value_8 = value_8._value if not value_8._state else value_8.get()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_8, "createResolve", "createResolve", True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l795_04ea3e215e_5
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_11, True)
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "ctx", True)
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "baseUrl", True)
        value_15 = _Cell(value_14)
        value_16 = _Vector([value_15], 1)
        local_t2p_l796_5bc983b448_16 = _Cell(value_16)
        value_18 = local_t2p_l796_5bc983b448_16
        value_19 = value_18
        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_19, "createResolve", True, True)
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_7, value_20, True)
        value_22 = local_t2p_l795_04ea3e215e_5
        value_23 = local_t2p_l790_c854a6275b_0
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l791_77a3dcc44d_1
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l792_e80decd9ae_2
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l793_344a959441_3
        value_30 = _Cell(value_29)
        value_31 = local_t2p_l794_27b0d47a26_4
        value_32 = _Cell(value_31)
        def value_33(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_bf48bbf464(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_34 = capture0._value if not capture0._state else capture0.get()
                value_35 = _storage._copy_e18b50ad06c684(value_34, True)
                value_36 = _Cell(value_35)
                value_37 = capture1._value if not capture1._state else capture1.get()
                value_38 = _Cell(value_37)
                value_39 = capture2._value if not capture2._state else capture2.get()
                value_40 = _Cell(value_39)
                value_41 = capture3._value if not capture3._state else capture3.get()
                value_42 = _Cell(value_41)
                value_43 = capture4._value if not capture4._state else capture4.get()
                value_44 = _Cell(value_43)
                return value_33(value_36, value_38, value_40, value_42, value_44)
            return _Function(unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_bf48bbf464, invoke, clone, state._function_code(unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_bf48bbf464), (state, capture0, capture1, capture2, capture3, capture4,))
        value_45 = value_33(value_24, value_26, value_28, value_30, value_32)
        value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_22, value_45, True)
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
    try:
        value_1 = unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts__initia_4b1c67f0a0(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
