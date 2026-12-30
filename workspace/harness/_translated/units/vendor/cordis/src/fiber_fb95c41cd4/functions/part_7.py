# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_t2p_module_de_0353123032 = False
def fn_vendor_cordis_src_fiber_ts_t2p_module_de_0353123032(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_module_de_0353123032"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_de_0353123032, unit_5b13a77dc822, unit_5eff9a3dc39c
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_de_0353123032:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_de_0353123032 = True
    try:
        value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_2, value_4], 2)
        local_t2p_l109_9cb708f1bd_5 = _Cell(value_5)
        value_7 = local_t2p_l109_9cb708f1bd_5
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_module_im_39851cb6bb = False
def fn_vendor_cordis_src_fiber_ts_t2p_module_im_39851cb6bb(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_module_im_39851cb6bb"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_im_39851cb6bb, unit_11ed6c08da3e, unit_5f1acd6a945c, unit_60fbd6d9aa40
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_im_39851cb6bb:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_im_39851cb6bb = True
    try:
        def value_1():
            def invoke():
                return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_module_re_16825a23a5(state)
            def clone():
                return value_1()
            return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_module_re_16825a23a5, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_module_re_16825a23a5), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "defineProperty", "@deepseek-ai/cosmokit", value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_module_re_16825a23a5(state)
            def clone():
                return value_5()
            return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_module_re_16825a23a5, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_module_re_16825a23a5), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "isNullable", "@deepseek-ai/cosmokit", value_6, True)
        value_8 = _Cell(value_7)
        def value_9():
            def invoke():
                return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c(state)
            def clone():
                return value_9()
            return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c), (state, ))
        value_10 = value_9()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "buildOuterStack", "./utils.ts", value_10, True)
        value_12 = _Cell(value_11)
        def value_13():
            def invoke():
                return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c(state)
            def clone():
                return value_13()
            return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c), (state, ))
        value_14 = value_13()
        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "composeError", "./utils.ts", value_14, True)
        value_16 = _Cell(value_15)
        def value_17():
            def invoke():
                return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c(state)
            def clone():
                return value_17()
            return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "DisposableList", "./utils.ts", value_18, True)
        value_20 = _Cell(value_19)
        def value_21():
            def invoke():
                return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c(state)
            def clone():
                return value_21()
            return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c), (state, ))
        value_22 = value_21()
        value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "getTraceable", "./utils.ts", value_22, True)
        value_24 = _Cell(value_23)
        def value_25():
            def invoke():
                return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c(state)
            def clone():
                return value_25()
            return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c), (state, ))
        value_26 = value_25()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "isConstructor", "./utils.ts", value_26, True)
        value_28 = _Cell(value_27)
        def value_29():
            def invoke():
                return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c(state)
            def clone():
                return value_29()
            return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c), (state, ))
        value_30 = value_29()
        value_31 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "isObject", "./utils.ts", value_30, True)
        value_32 = _Cell(value_31)
        def value_33():
            def invoke():
                return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c(state)
            def clone():
                return value_33()
            return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c), (state, ))
        value_34 = value_33()
        value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "symbols", "./utils.ts", value_34, True)
        value_36 = _Cell(value_35)
        value_37 = _Vector([value_4, value_8, value_12, value_16, value_20, value_24, value_28, value_32, value_36], 9)
        local_t2p_l111_90fcc95819_37 = _Cell(value_37)
        value_39 = local_t2p_l111_90fcc95819_37
        return value_39
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_1960___f5b5586f9e = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_1960___f5b5586f9e(state, local_t2p_l121_e79894b9e9_0, local_t2p_l122_6062ad4e09_1, local_t2p_l123_b768544202_2, local_t2p_l124_90f030d837_3, local_t2p_l125_dfc203f750_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_1960___f5b5586f9e"
    if not _by_value:
        local_t2p_l125_dfc203f750_4 = local_t2p_l125_dfc203f750_4._value if not local_t2p_l125_dfc203f750_4._state else local_t2p_l125_dfc203f750_4.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_1960___f5b5586f9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_1960___f5b5586f9e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_1960___f5b5586f9e = True
    try:
        value_6 = local_t2p_l125_dfc203f750_4
        value_7 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = "object"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_9, value_11, True)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
        if value_15:
            value_17 = local_t2p_l125_dfc203f750_4
            value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "key", True)
            value_16 = value_18
        else:
            value_19 = local_t2p_l125_dfc203f750_4
            value_16 = value_19
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_6198_70ef113c75 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_6198_70ef113c75(state, local_t2p_l220_e44eb8cb0e_0, local_t2p_l221_d6c300ab65_1, local_t2p_l222_6f0d581dde_2, local_t2p_l223_5ab93ccfa9_3, local_t2p_l224_cf6aece5de_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_6198_70ef113c75"
    if not _by_value:
        local_t2p_l220_e44eb8cb0e_0 = local_t2p_l220_e44eb8cb0e_0._value if not local_t2p_l220_e44eb8cb0e_0._state else local_t2p_l220_e44eb8cb0e_0.get()
        local_t2p_l221_d6c300ab65_1 = local_t2p_l221_d6c300ab65_1._value if not local_t2p_l221_d6c300ab65_1._state else local_t2p_l221_d6c300ab65_1.get()
        local_t2p_l222_6f0d581dde_2 = local_t2p_l222_6f0d581dde_2._value if not local_t2p_l222_6f0d581dde_2._state else local_t2p_l222_6f0d581dde_2.get()
        local_t2p_l224_cf6aece5de_4 = local_t2p_l224_cf6aece5de_4._value if not local_t2p_l224_cf6aece5de_4._state else local_t2p_l224_cf6aece5de_4.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_6198_70ef113c75, unit_51fda80c043a, unit_cb6cd422308a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_6198_70ef113c75:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_f as unit_cb6cd422308a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_6198_70ef113c75 = True
    try:
        value_6 = local_t2p_l220_e44eb8cb0e_0
        value_7 = local_t2p_l224_cf6aece5de_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l221_d6c300ab65_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l222_6f0d581dde_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l224_cf6aece5de_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_fn_6198___59ad03a345(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_12_4d77ccf905 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_12_4d77ccf905(state, local_t2p_l243_ca8ea9adc4_0, local_t2p_l244_a1c0e986e2_1, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_12_4d77ccf905"
    if not _by_value:
        local_t2p_l244_a1c0e986e2_1 = local_t2p_l244_a1c0e986e2_1._value if not local_t2p_l244_a1c0e986e2_1._state else local_t2p_l244_a1c0e986e2_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_12_4d77ccf905, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_12_4d77ccf905:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_12_4d77ccf905 = True
    try:
        value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "fiber", True, True)
        local_t2p_l245_2dbae27358_3 = value_3
        value_5 = local_t2p_l245_2dbae27358_3
        value_6 = local_t2p_l244_a1c0e986e2_1
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_5, value_6, True)
        local_t2p_l246_0cb76d6b74_7 = True
        while True:
            value_9 = local_t2p_l246_0cb76d6b74_7
            value_10 = value_9
            if not value_9:
                value_11 = local_t2p_l245_2dbae27358_3
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11, True)
                value_13 = local_t2p_l245_2dbae27358_3
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13, True)
                value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "parent", True)
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "fiber", True)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_12, value_16, True)
                value_18 = not (value_17)
                value_19 = value_18
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_19,))
                value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_20, True)
                value_10 = value_21
            value_22 = value_10
            if not value_22:
                break
            try:
                local_t2p_l246_0cb76d6b74_7 = False
                value_23 = local_t2p_l245_2dbae27358_3
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23, True)
                value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "runtime", True)
                local_t2p_l247_8ba40fafca_25 = value_25
                value_27 = local_t2p_l247_8ba40fafca_25
                value_28 = value_27.tag
                value_29 = value_28 == 0
                value_30 = value_29
                if not value_29:
                    value_31 = local_t2p_l247_8ba40fafca_25
                    value_32 = value_31.tag
                    value_33 = value_32 == 1
                    value_30 = value_33
                if value_30:
                    value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_34 = value_35
                else:
                    value_36 = local_t2p_l247_8ba40fafca_25
                    value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "name", True)
                    value_34 = value_37
                value_38 = value_34
                value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_38, True)
                if value_39:
                    value_40 = local_t2p_l245_2dbae27358_3
                    value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_40, True)
                    value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_41, "runtime", True)
                    value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, "name", True)
                    return value_43
                else:
                    pass
                value_44 = local_t2p_l245_2dbae27358_3
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44, True)
                value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_45, "parent", True)
                value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, "fiber", True)
                local_t2p_l248_babe08786a_47 = value_47
                value_49 = local_t2p_l245_2dbae27358_3
                value_50 = local_t2p_l248_babe08786a_47
                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_49, value_50, True)
                value_52 = local_t2p_l248_babe08786a_47
                value_53 = value_52
                value_54 = value_53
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
        value_55 = "root"
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
        return value_56
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_57
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_fbce4cbe3d = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_158_fbce4cbe3d(state, local_t2p_l434_82ee72bd7a_0, local_t2p_l435_db9aa165d2_1, local_t2p_l436_f9299e6a57_2, local_t2p_l437_889804e607_3, local_t2p_l438_aa2616c465_4, local_t2p_l439_3c123da189_5, local_t2p_l440_8d797c0d3a_6, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_158_fbce4cbe3d"
    if not _by_value:
        local_t2p_l434_82ee72bd7a_0 = local_t2p_l434_82ee72bd7a_0._value if not local_t2p_l434_82ee72bd7a_0._state else local_t2p_l434_82ee72bd7a_0.get()
        local_t2p_l435_db9aa165d2_1 = local_t2p_l435_db9aa165d2_1._value if not local_t2p_l435_db9aa165d2_1._state else local_t2p_l435_db9aa165d2_1.get()
        local_t2p_l436_f9299e6a57_2 = local_t2p_l436_f9299e6a57_2._value if not local_t2p_l436_f9299e6a57_2._state else local_t2p_l436_f9299e6a57_2.get()
        local_t2p_l437_889804e607_3 = local_t2p_l437_889804e607_3._value if not local_t2p_l437_889804e607_3._state else local_t2p_l437_889804e607_3.get()
        local_t2p_l438_aa2616c465_4 = local_t2p_l438_aa2616c465_4._value if not local_t2p_l438_aa2616c465_4._state else local_t2p_l438_aa2616c465_4.get()
        local_t2p_l439_3c123da189_5 = local_t2p_l439_3c123da189_5._value if not local_t2p_l439_3c123da189_5._state else local_t2p_l439_3c123da189_5.get()
        local_t2p_l440_8d797c0d3a_6 = local_t2p_l440_8d797c0d3a_6._value if not local_t2p_l440_8d797c0d3a_6._state else local_t2p_l440_8d797c0d3a_6.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_fbce4cbe3d, unit_51fda80c043a, unit_60fbd6d9aa40, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_fbce4cbe3d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_fbce4cbe3d = True
    try:
        value_8 = local_t2p_l440_8d797c0d3a_6
        value_9 = local_t2p_l438_aa2616c465_4
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9, True)
        local_t2p_l441_8510a59661_10 = value_10
        value_12 = local_t2p_l441_8510a59661_10
        value_13 = "next"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_14, True)
        local_t2p_l442_981916214f_15 = value_15
        value_17 = local_t2p_l441_8510a59661_10
        value_18 = local_t2p_l442_981916214f_15
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
        local_t2p_l443_7cdff1acde_19 = value_19
        value_21 = local_t2p_l443_7cdff1acde_19
        value_22 = local_t2p_l441_8510a59661_10
        value_23 = local_t2p_l442_981916214f_15
        value_24 = _Vector([], 0)
        local_t2p_l444_0c7325cf67_24 = _Cell(value_24)
        value_26 = local_t2p_l444_0c7325cf67_24
        value_27 = value_26
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_21, value_22, value_23, value_27, True)
        value_29 = value_28
        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_8, value_29, True)
        value_31 = local_t2p_l440_8d797c0d3a_6
        value_32 = local_t2p_l434_82ee72bd7a_0
        value_33 = _Cell(value_32)
        value_34 = local_t2p_l435_db9aa165d2_1
        value_35 = _Cell(value_34)
        value_36 = local_t2p_l436_f9299e6a57_2
        value_37 = _Cell(value_36)
        value_38 = local_t2p_l437_889804e607_3
        value_39 = _Cell(value_38)
        value_40 = local_t2p_l438_aa2616c465_4
        value_41 = _Cell(value_40)
        value_42 = local_t2p_l439_3c123da189_5
        value_43 = _Cell(value_42)
        def value_44(capture0, capture1, capture2, capture3, capture4, capture5):
            def invoke(argument6):
                return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_158_3f2343c499(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
            def clone():
                value_45 = capture0._value if not capture0._state else capture0.get()
                value_46 = _storage._copy_e18b50ad06c684(value_45, True)
                value_47 = _Cell(value_46)
                value_48 = capture1._value if not capture1._state else capture1.get()
                value_49 = _Cell(value_48)
                value_50 = capture2._value if not capture2._state else capture2.get()
                value_51 = _storage._copy_e18b50ad06c684(value_50, True)
                value_52 = _Cell(value_51)
                value_53 = capture3._value if not capture3._state else capture3.get()
                value_54 = _Cell(value_53)
                value_55 = capture4._value if not capture4._state else capture4.get()
                value_56 = _Cell(value_55)
                value_57 = capture5._value if not capture5._state else capture5.get()
                value_58 = _Cell(value_57)
                return value_44(value_47, value_49, value_52, value_54, value_56, value_58)
            return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_158_3f2343c499, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_158_3f2343c499), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
        value_59 = value_44(value_33, value_35, value_37, value_39, value_41, value_43)
        value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_31, value_59, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_1c90bd0640 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_158_1c90bd0640(state, local_t2p_l473_c953517ffb_0, local_t2p_l474_1c07885d0b_1, local_t2p_l475_7e914a0058_2, local_t2p_l476_ffeb3cef7b_3, local_t2p_l477_c38470c0d3_4, local_t2p_l478_ae37251f97_5, local_t2p_l479_05409d6a8c_6, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_158_1c90bd0640"
    if not _by_value:
        local_t2p_l473_c953517ffb_0 = local_t2p_l473_c953517ffb_0._value if not local_t2p_l473_c953517ffb_0._state else local_t2p_l473_c953517ffb_0.get()
        local_t2p_l474_1c07885d0b_1 = local_t2p_l474_1c07885d0b_1._value if not local_t2p_l474_1c07885d0b_1._state else local_t2p_l474_1c07885d0b_1.get()
        local_t2p_l475_7e914a0058_2 = local_t2p_l475_7e914a0058_2._value if not local_t2p_l475_7e914a0058_2._state else local_t2p_l475_7e914a0058_2.get()
        local_t2p_l476_ffeb3cef7b_3 = local_t2p_l476_ffeb3cef7b_3._value if not local_t2p_l476_ffeb3cef7b_3._state else local_t2p_l476_ffeb3cef7b_3.get()
        local_t2p_l477_c38470c0d3_4 = local_t2p_l477_c38470c0d3_4._value if not local_t2p_l477_c38470c0d3_4._state else local_t2p_l477_c38470c0d3_4.get()
        local_t2p_l478_ae37251f97_5 = local_t2p_l478_ae37251f97_5._value if not local_t2p_l478_ae37251f97_5._state else local_t2p_l478_ae37251f97_5.get()
        local_t2p_l479_05409d6a8c_6 = local_t2p_l479_05409d6a8c_6._value if not local_t2p_l479_05409d6a8c_6._state else local_t2p_l479_05409d6a8c_6.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_1c90bd0640, unit_2f3b6f3333d2, unit_514c3ba0a3be, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_1c90bd0640:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_1c90bd0640 = True
    try:
        value_8 = local_t2p_l479_05409d6a8c_6
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8, True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_9, True)
        if value_10:
            value_11 = local_t2p_l479_05409d6a8c_6
            value_12 = local_t2p_l473_c953517ffb_0
            value_13 = _Cell(value_12)
            value_14 = local_t2p_l474_1c07885d0b_1
            value_15 = _Cell(value_14)
            value_16 = local_t2p_l475_7e914a0058_2
            value_17 = _Cell(value_16)
            value_18 = local_t2p_l476_ffeb3cef7b_3
            value_19 = _Cell(value_18)
            value_20 = local_t2p_l477_c38470c0d3_4
            value_21 = _Cell(value_20)
            value_22 = local_t2p_l478_ae37251f97_5
            value_23 = _Cell(value_22)
            def value_24(capture0, capture1, capture2, capture3, capture4, capture5):
                def invoke(argument6):
                    return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_158_f073c004f8(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                def clone():
                    value_25 = capture0._value if not capture0._state else capture0.get()
                    value_26 = _storage._copy_e18b50ad06c684(value_25, True)
                    value_27 = _Cell(value_26)
                    value_28 = capture1._value if not capture1._state else capture1.get()
                    value_29 = _Cell(value_28)
                    value_30 = capture2._value if not capture2._state else capture2.get()
                    value_31 = _storage._copy_e18b50ad06c684(value_30, True)
                    value_32 = _Cell(value_31)
                    value_33 = capture3._value if not capture3._state else capture3.get()
                    value_34 = _Cell(value_33)
                    value_35 = capture4._value if not capture4._state else capture4.get()
                    value_36 = _Cell(value_35)
                    value_37 = capture5._value if not capture5._state else capture5.get()
                    value_38 = _Cell(value_37)
                    return value_24(value_27, value_29, value_32, value_34, value_36, value_38)
                return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_158_f073c004f8, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_158_f073c004f8), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
            value_39 = value_24(value_13, value_15, value_17, value_19, value_21, value_23)
            value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_39, True)
        else:
            value_41 = local_t2p_l479_05409d6a8c_6
            value_42 = local_t2p_l473_c953517ffb_0
            value_43 = _Cell(value_42)
            value_44 = local_t2p_l474_1c07885d0b_1
            value_45 = _Cell(value_44)
            value_46 = local_t2p_l475_7e914a0058_2
            value_47 = _Cell(value_46)
            value_48 = local_t2p_l476_ffeb3cef7b_3
            value_49 = _Cell(value_48)
            value_50 = local_t2p_l477_c38470c0d3_4
            value_51 = _Cell(value_50)
            value_52 = local_t2p_l478_ae37251f97_5
            value_53 = _Cell(value_52)
            def value_54(capture0, capture1, capture2, capture3, capture4, capture5):
                def invoke(argument6):
                    return unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_158_f0048b09c1(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                def clone():
                    value_55 = capture0._value if not capture0._state else capture0.get()
                    value_56 = _storage._copy_e18b50ad06c684(value_55, True)
                    value_57 = _Cell(value_56)
                    value_58 = capture1._value if not capture1._state else capture1.get()
                    value_59 = _Cell(value_58)
                    value_60 = capture2._value if not capture2._state else capture2.get()
                    value_61 = _storage._copy_e18b50ad06c684(value_60, True)
                    value_62 = _Cell(value_61)
                    value_63 = capture3._value if not capture3._state else capture3.get()
                    value_64 = _Cell(value_63)
                    value_65 = capture4._value if not capture4._state else capture4.get()
                    value_66 = _Cell(value_65)
                    value_67 = capture5._value if not capture5._state else capture5.get()
                    value_68 = _Cell(value_67)
                    return value_54(value_57, value_59, value_62, value_64, value_66, value_68)
                return _Function(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_158_f0048b09c1, invoke, clone, state._function_code(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_158_f0048b09c1), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
            value_69 = value_54(value_43, value_45, value_47, value_49, value_51, value_53)
            value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_41, value_69, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_24_05c5546442 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_24_05c5546442(state, local_t2p_l1283_c52587626a_0, local_t2p_l1284_8eb395771a_1, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_24_05c5546442"
    if not _by_value:
        local_t2p_l1284_8eb395771a_1 = local_t2p_l1284_8eb395771a_1._value if not local_t2p_l1284_8eb395771a_1._state else local_t2p_l1284_8eb395771a_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_24_05c5546442, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_24_05c5546442:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_24_05c5546442 = True
    try:
        value_3 = local_t2p_l1284_8eb395771a_1
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "ctx", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "fiber", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "config", True)
        return value_6
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2484_2ac2fa3f7b = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2484_2ac2fa3f7b(state, local_t2p_l1303_885e366366_0, local_t2p_l1304_72c49bd72d_1, local_t2p_l1305_e2e8581b30_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2484_2ac2fa3f7b"
    if not _by_value:
        local_t2p_l1303_885e366366_0 = local_t2p_l1303_885e366366_0._value if not local_t2p_l1303_885e366366_0._state else local_t2p_l1303_885e366366_0.get()
        local_t2p_l1304_72c49bd72d_1 = local_t2p_l1304_72c49bd72d_1._value if not local_t2p_l1304_72c49bd72d_1._state else local_t2p_l1304_72c49bd72d_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2484_2ac2fa3f7b, unit_065c0f55de4e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2484_2ac2fa3f7b:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_3 as unit_065c0f55de4e
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2484_2ac2fa3f7b = True
    try:
        value_4 = local_t2p_l1303_885e366366_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l1304_72c49bd72d_1
        value_7 = unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_method_24_838dd93614(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_9d0614bfb3 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_9d0614bfb3(state, local_t2p_l1366_2ccc6e7158_0, local_t2p_l1367_ce48224e42_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_9d0614bfb3"
    if not _by_value:
        local_t2p_l1366_2ccc6e7158_0 = local_t2p_l1366_2ccc6e7158_0._value if not local_t2p_l1366_2ccc6e7158_0._state else local_t2p_l1366_2ccc6e7158_0.get()
        local_t2p_l1367_ce48224e42_1 = local_t2p_l1367_ce48224e42_1._value if not local_t2p_l1367_ce48224e42_1._state else local_t2p_l1367_ce48224e42_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_9d0614bfb3, unit_4d00454b338b, unit_4d89f1d7a209, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_9d0614bfb3:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_9d0614bfb3 = True
    try:
        value_3 = local_t2p_l1367_ce48224e42_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_3, True)
        local_t2p_l1368_9f37d3b063_4 = value_4
        value_6 = "_error"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        local_t2p_l1369_e6ab000651_7 = value_7
        value_9 = local_t2p_l1367_ce48224e42_1
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_9, "reason_25976", True)
        local_t2p_l1370_e51ccdc48c_10 = value_10
        value_12 = local_t2p_l1368_9f37d3b063_4
        value_13 = local_t2p_l1369_e6ab000651_7
        value_14 = local_t2p_l1370_e51ccdc48c_10
        value_15 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_12, value_13, value_14, True, True)
        value_16 = local_t2p_l1370_e51ccdc48c_10
        value_17 = value_16
        value_18 = value_17
        value_19 = local_t2p_l1367_ce48224e42_1
        value_20 = local_t2p_l1366_2ccc6e7158_0
        value_21 = _Cell(value_20)
        def value_22(capture0):
            def invoke(argument1):
                return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_255_d97ff78dbc(state, capture0, _Cell(argument1))
            def clone():
                value_23 = capture0._value if not capture0._state else capture0.get()
                value_24 = _Cell(value_23)
                return value_22(value_24)
            return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_255_d97ff78dbc, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_255_d97ff78dbc), (state, capture0,))
        value_25 = value_22(value_21)
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_25, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_109052e58d = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_109052e58d(state, local_t2p_l1403_a9d081a42f_0, local_t2p_l1404_188807efad_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_109052e58d"
    if not _by_value:
        local_t2p_l1403_a9d081a42f_0 = local_t2p_l1403_a9d081a42f_0._value if not local_t2p_l1403_a9d081a42f_0._state else local_t2p_l1403_a9d081a42f_0.get()
        local_t2p_l1404_188807efad_1 = local_t2p_l1404_188807efad_1._value if not local_t2p_l1404_188807efad_1._state else local_t2p_l1404_188807efad_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_109052e58d, unit_a28d0c353178, unit_dcd72f028c34
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_109052e58d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_109052e58d = True
    try:
        value_3 = local_t2p_l1404_188807efad_1
        value_4 = local_t2p_l1404_188807efad_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l1403_a9d081a42f_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_255_989d3c61f5(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_255_989d3c61f5, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_255_989d3c61f5), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_9d5adc1dcf = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_9d5adc1dcf(state, local_t2p_l1419_3bca362783_0, local_t2p_l1420_5cc24457d0_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_9d5adc1dcf"
    if not _by_value:
        local_t2p_l1419_3bca362783_0 = local_t2p_l1419_3bca362783_0._value if not local_t2p_l1419_3bca362783_0._state else local_t2p_l1419_3bca362783_0.get()
        local_t2p_l1420_5cc24457d0_1 = local_t2p_l1420_5cc24457d0_1._value if not local_t2p_l1420_5cc24457d0_1._state else local_t2p_l1420_5cc24457d0_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_9d5adc1dcf, unit_51fda80c043a, unit_5bbac5f8a3a6, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_9d5adc1dcf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_9d5adc1dcf = True
    try:
        value_3 = local_t2p_l1420_5cc24457d0_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "impl_25665", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "dependents", True)
        local_t2p_l1421_7a7f85c6ff_5 = value_5
        value_7 = local_t2p_l1421_7a7f85c6ff_5
        value_8 = "add"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l1422_0c1ef68a4a_10 = value_10
        value_12 = local_t2p_l1421_7a7f85c6ff_5
        value_13 = local_t2p_l1422_0c1ef68a4a_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l1423_b61c97da51_14 = value_14
        value_16 = local_t2p_l1423_b61c97da51_14
        value_17 = local_t2p_l1421_7a7f85c6ff_5
        value_18 = local_t2p_l1422_0c1ef68a4a_10
        value_19 = local_t2p_l1420_5cc24457d0_1
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_19, True)
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l1424_668479c746_22 = _Cell(value_22)
        value_24 = local_t2p_l1424_668479c746_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_25, True)
        value_27 = value_26
        value_28 = local_t2p_l1420_5cc24457d0_1
        value_29 = local_t2p_l1419_3bca362783_0
        value_30 = _Cell(value_29)
        def value_31(capture0):
            def invoke(argument1):
                return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_255_fb6d8e25bb(state, capture0, _Cell(argument1))
            def clone():
                value_32 = capture0._value if not capture0._state else capture0.get()
                value_33 = _Cell(value_32)
                return value_31(value_33)
            return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_255_fb6d8e25bb, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_255_fb6d8e25bb), (state, capture0,))
        value_34 = value_31(value_30)
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_34, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2809_198d1c4826 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2809_198d1c4826(state, local_t2p_l1479_a540d97b25_0, local_t2p_l1480_981f205935_1, local_t2p_l1481_4fb054f1df_2, local_t2p_l1482_aa6db7a8dd_3, local_t2p_l1483_6c868bb847_4, local_t2p_l1484_3f2dd37de8_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2809_198d1c4826"
    if not _by_value:
        local_t2p_l1479_a540d97b25_0 = local_t2p_l1479_a540d97b25_0._value if not local_t2p_l1479_a540d97b25_0._state else local_t2p_l1479_a540d97b25_0.get()
        local_t2p_l1480_981f205935_1 = local_t2p_l1480_981f205935_1._value if not local_t2p_l1480_981f205935_1._state else local_t2p_l1480_981f205935_1.get()
        local_t2p_l1481_4fb054f1df_2 = local_t2p_l1481_4fb054f1df_2._value if not local_t2p_l1481_4fb054f1df_2._state else local_t2p_l1481_4fb054f1df_2.get()
        local_t2p_l1482_aa6db7a8dd_3 = local_t2p_l1482_aa6db7a8dd_3._value if not local_t2p_l1482_aa6db7a8dd_3._state else local_t2p_l1482_aa6db7a8dd_3.get()
        local_t2p_l1484_3f2dd37de8_5 = local_t2p_l1484_3f2dd37de8_5._value if not local_t2p_l1484_3f2dd37de8_5._state else local_t2p_l1484_3f2dd37de8_5.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2809_198d1c4826, unit_ce1b27041777
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2809_198d1c4826:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2809_198d1c4826 = True
    try:
        value_7 = local_t2p_l1479_a540d97b25_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1480_981f205935_1
        value_10 = local_t2p_l1484_3f2dd37de8_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1481_4fb054f1df_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1482_aa6db7a8dd_3
        value_15 = _Cell(value_14)
        value_16 = unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_fn_28091__8fabe61044(state, value_8, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_431f84c1f9 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_275_431f84c1f9(state, local_t2p_l1596_c4e2ed7e59_0, local_t2p_l1597_81ec187a82_1, local_t2p_l1598_3960fbc2a8_2, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_275_431f84c1f9"
    if not _by_value:
        local_t2p_l1596_c4e2ed7e59_0 = local_t2p_l1596_c4e2ed7e59_0._value if not local_t2p_l1596_c4e2ed7e59_0._state else local_t2p_l1596_c4e2ed7e59_0.get()
        local_t2p_l1597_81ec187a82_1 = local_t2p_l1597_81ec187a82_1._value if not local_t2p_l1597_81ec187a82_1._state else local_t2p_l1597_81ec187a82_1.get()
        local_t2p_l1598_3960fbc2a8_2 = local_t2p_l1598_3960fbc2a8_2._value if not local_t2p_l1598_3960fbc2a8_2._state else local_t2p_l1598_3960fbc2a8_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_431f84c1f9, unit_a0a667bbea49, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_431f84c1f9:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_431f84c1f9 = True
    try:
        value_4 = local_t2p_l1598_3960fbc2a8_2
        value_5 = local_t2p_l1598_3960fbc2a8_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, "info_27540", value_6, True)
        value_8 = local_t2p_l1598_3960fbc2a8_2
        value_9 = local_t2p_l1596_c4e2ed7e59_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1597_81ec187a82_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_275_61eed70259(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                return value_13(value_15, value_17)
            return _Function(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_275_61eed70259, invoke, clone, state._function_code(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_275_61eed70259), (state, capture0, capture1,))
        value_18 = value_13(value_10, value_12)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_18, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_abeec134fc = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_275_abeec134fc(state, local_t2p_l1599_184872641d_0, local_t2p_l1600_5e2900c696_1, local_t2p_l1601_90253dd017_2, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_275_abeec134fc"
    if not _by_value:
        local_t2p_l1599_184872641d_0 = local_t2p_l1599_184872641d_0._value if not local_t2p_l1599_184872641d_0._state else local_t2p_l1599_184872641d_0.get()
        local_t2p_l1600_5e2900c696_1 = local_t2p_l1600_5e2900c696_1._value if not local_t2p_l1600_5e2900c696_1._state else local_t2p_l1600_5e2900c696_1.get()
        local_t2p_l1601_90253dd017_2 = local_t2p_l1601_90253dd017_2._value if not local_t2p_l1601_90253dd017_2._state else local_t2p_l1601_90253dd017_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_abeec134fc, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_abeec134fc:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_abeec134fc = True
    try:
        value_4 = local_t2p_l1601_90253dd017_2
        value_5 = local_t2p_l1601_90253dd017_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "@t2:async:27540:27544:parameterInput", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_6, True)
        value_8 = local_t2p_l1601_90253dd017_2
        value_9 = local_t2p_l1599_184872641d_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1600_5e2900c696_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return fn_vendor_cordis_src_fiber_ts_t2p_async_275_431f84c1f9(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                return value_13(value_15, value_17)
            return _Function(fn_vendor_cordis_src_fiber_ts_t2p_async_275_431f84c1f9, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_async_275_431f84c1f9), (state, capture0, capture1,))
        value_18 = value_13(value_10, value_12)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_18, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_26a63d628d = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_26a63d628d(state, local_t2p_l1726_00abcf0e1f_0, local_t2p_l1727_5c9ab8bba3_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_26a63d628d"
    if not _by_value:
        local_t2p_l1726_00abcf0e1f_0 = local_t2p_l1726_00abcf0e1f_0._value if not local_t2p_l1726_00abcf0e1f_0._state else local_t2p_l1726_00abcf0e1f_0.get()
        local_t2p_l1727_5c9ab8bba3_1 = local_t2p_l1727_5c9ab8bba3_1._value if not local_t2p_l1727_5c9ab8bba3_1._state else local_t2p_l1727_5c9ab8bba3_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_26a63d628d, unit_514c3ba0a3be, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_26a63d628d:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_26a63d628d = True
    try:
        value_3 = local_t2p_l1727_5c9ab8bba3_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "execution_26746", "execution", False, True)
        value_5 = local_t2p_l1727_5c9ab8bba3_1
        value_6 = local_t2p_l1726_00abcf0e1f_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_265_468483f475(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_265_468483f475, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_265_468483f475), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_c0ee391346 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_285_c0ee391346(state, local_t2p_l1745_aac493346b_0, local_t2p_l1746_0f8e5d6a4a_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_285_c0ee391346"
    if not _by_value:
        local_t2p_l1745_aac493346b_0 = local_t2p_l1745_aac493346b_0._value if not local_t2p_l1745_aac493346b_0._state else local_t2p_l1745_aac493346b_0.get()
        local_t2p_l1746_0f8e5d6a4a_1 = local_t2p_l1746_0f8e5d6a4a_1._value if not local_t2p_l1746_0f8e5d6a4a_1._state else local_t2p_l1746_0f8e5d6a4a_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_c0ee391346, unit_46d50e75275d, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_c0ee391346:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_c0ee391346 = True
    try:
        value_3 = local_t2p_l1746_0f8e5d6a4a_1
        value_4 = local_t2p_l1746_0f8e5d6a4a_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "_error", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_6, True)
        value_8 = local_t2p_l1746_0f8e5d6a4a_1
        value_9 = local_t2p_l1745_aac493346b_0
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1):
                return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_285_eac0699ece(state, capture0, _Cell(argument1))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_285_eac0699ece, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_285_eac0699ece), (state, capture0,))
        value_14 = value_11(value_10)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_met_b729afb602 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_met_b729afb602(state, local_t2p_l1801_9eb8df6596_0, local_t2p_l1802_17c11b5b6a_1, local_t2p_l1803_f4c2f3757b_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_met_b729afb602"
    if not _by_value:
        local_t2p_l1801_9eb8df6596_0 = local_t2p_l1801_9eb8df6596_0._value if not local_t2p_l1801_9eb8df6596_0._state else local_t2p_l1801_9eb8df6596_0.get()
        local_t2p_l1802_17c11b5b6a_1 = local_t2p_l1802_17c11b5b6a_1._value if not local_t2p_l1802_17c11b5b6a_1._state else local_t2p_l1802_17c11b5b6a_1.get()
        local_t2p_l1803_f4c2f3757b_2 = local_t2p_l1803_f4c2f3757b_2._value if not local_t2p_l1803_f4c2f3757b_2._state else local_t2p_l1803_f4c2f3757b_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_met_b729afb602, unit_a28d0c353178, unit_dcd72f028c34
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_met_b729afb602:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_met_b729afb602 = True
    try:
        value_4 = local_t2p_l1802_17c11b5b6a_1
        value_5 = local_t2p_l1803_f4c2f3757b_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_4, value_5, True)
        local_t2p_l1804_e97a3c71a2_6 = value_6
        value_8 = None
        try:
            try:
                value_10 = local_t2p_l1804_e97a3c71a2_6
                value_11 = local_t2p_l1801_9eb8df6596_0
                value_12 = _Cell(value_11)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_288_cbfaea2afe(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0._value if not capture0._state else capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_288_cbfaea2afe, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_288_cbfaea2afe), (state, capture0,))
                value_16 = value_13(value_12)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_10, value_16, True)
                raise _Return(value_17)
            except _Thrown as value_9:
                if value_9.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l1805_e6b1443515_17 = _Cell(value_9.value)
                    value_19 = local_t2p_l1804_e97a3c71a2_6
                    value_20 = local_t2p_l1805_e6b1443515_17._value if not local_t2p_l1805_e6b1443515_17._state else local_t2p_l1805_e6b1443515_17.get()
                    value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_19, value_20, True)
                    value_22 = local_t2p_l1804_e97a3c71a2_6
                    value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_22, True)
                    raise _Return(value_23)
                else:
                    raise
        except BaseException as value_9:
            value_8 = value_9
        if not isinstance(value_8, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_8):
                    pass
            except BaseException as value_9:
                value_8 = value_9
        if value_8 is not None:
            raise value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1109_0fa5e53929 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1109_0fa5e53929(state, local_t2p_l1980_83959ea4b5_0, local_t2p_l1981_c0379a5fc1_1, local_t2p_l1982_6cf48d280e_2, local_t2p_l1983_bde9d906fe_3, local_t2p_l1984_2b51bcf4b0_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1109_0fa5e53929"
    if not _by_value:
        local_t2p_l1980_83959ea4b5_0 = local_t2p_l1980_83959ea4b5_0._value if not local_t2p_l1980_83959ea4b5_0._state else local_t2p_l1980_83959ea4b5_0.get()
        local_t2p_l1981_c0379a5fc1_1 = local_t2p_l1981_c0379a5fc1_1._value if not local_t2p_l1981_c0379a5fc1_1._state else local_t2p_l1981_c0379a5fc1_1.get()
        local_t2p_l1982_6cf48d280e_2 = local_t2p_l1982_6cf48d280e_2._value if not local_t2p_l1982_6cf48d280e_2._state else local_t2p_l1982_6cf48d280e_2.get()
        local_t2p_l1984_2b51bcf4b0_4 = local_t2p_l1984_2b51bcf4b0_4._value if not local_t2p_l1984_2b51bcf4b0_4._state else local_t2p_l1984_2b51bcf4b0_4.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1109_0fa5e53929, unit_60fbd6d9aa40
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1109_0fa5e53929:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1109_0fa5e53929 = True
    try:
        value_6 = local_t2p_l1980_83959ea4b5_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l1984_2b51bcf4b0_4
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l1981_c0379a5fc1_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1982_6cf48d280e_2
        value_13 = _Cell(value_12)
        value_14 = unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_fn_11099__129289d77f(state, value_7, value_9, value_11, value_13)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_11576__2513c11e9a = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_11576__2513c11e9a(state, local_t2p_l2098_c450038df6_0, local_t2p_l2099_6c4d28240f_1, local_t2p_l2100_975617c521_2, local_t2p_l2101_1e0f983156_3, local_t2p_l2102_2598e014ed_4, local_t2p_l2103_5cfb7cc800_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_11576__2513c11e9a"
    if not _by_value:
        local_t2p_l2099_6c4d28240f_1 = local_t2p_l2099_6c4d28240f_1._value if not local_t2p_l2099_6c4d28240f_1._state else local_t2p_l2099_6c4d28240f_1.get()
        local_t2p_l2103_5cfb7cc800_5 = local_t2p_l2103_5cfb7cc800_5._value if not local_t2p_l2103_5cfb7cc800_5._state else local_t2p_l2103_5cfb7cc800_5.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_11576__2513c11e9a, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_11576__2513c11e9a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_11576__2513c11e9a = True
    try:
        value_7 = local_t2p_l2099_6c4d28240f_1
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "ctx", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "logger", True)
        local_t2p_l2104_b1b175acc2_9 = value_9
        value_11 = local_t2p_l2104_b1b175acc2_9
        value_12 = "error"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l2105_801448df85_14 = value_14
        value_16 = local_t2p_l2104_b1b175acc2_9
        value_17 = local_t2p_l2105_801448df85_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l2106_051697abad_18 = value_18
        value_20 = local_t2p_l2106_051697abad_18
        value_21 = local_t2p_l2104_b1b175acc2_9
        value_22 = local_t2p_l2105_801448df85_14
        value_23 = local_t2p_l2103_5cfb7cc800_5
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l2107_a0cbf44aea_25 = _Cell(value_25)
        value_27 = local_t2p_l2107_a0cbf44aea_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_28, True)
        value_30 = value_29
        return value_30
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_FiberError_63_be6790caed = False
def fn_vendor_cordis_src_fiber_ts_FiberError_63_be6790caed(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_FiberError_63_be6790caed"
    global _linked_fn_vendor_cordis_src_fiber_ts_FiberError_63_be6790caed, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_FiberError_63_be6790caed:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_FiberError_63_be6790caed = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "FiberError", True, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts__initializati_07ff3ac45c = False
def fn_vendor_cordis_src_fiber_ts__initializati_07ff3ac45c(state) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts__initializati_07ff3ac45c"
    global _linked_fn_vendor_cordis_src_fiber_ts__initializati_07ff3ac45c, unit_ce1b27041777
    if not _linked_fn_vendor_cordis_src_fiber_ts__initializati_07ff3ac45c:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        _linked_fn_vendor_cordis_src_fiber_ts__initializati_07ff3ac45c = True
    try:
        value_1 = unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts__initializati_6cd9713512(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
