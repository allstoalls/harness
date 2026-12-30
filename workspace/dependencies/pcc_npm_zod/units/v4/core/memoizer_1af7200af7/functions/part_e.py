# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_72eae002a3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_72eae002a3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_72eae002a3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_72eae002a3, unit_0d95b9352a6d, unit_30358faf9bf1, unit_5f1acd6a945c, unit_662d43ae8737, unit_8b34cb6ffd73
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_72eae002a3:
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_2 as unit_0d95b9352a6d
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_0 as unit_30358faf9bf1
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_5 as unit_662d43ae8737
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_72eae002a3 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_3ee6bd47ec
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_0d95b9352a6d.fn____npm_cache_packages_e149b34141797f1bdf_6bcccf9efb(state)
            def clone():
                return value_2()
            return _Function(unit_0d95b9352a6d.fn____npm_cache_packages_e149b34141797f1bdf_6bcccf9efb, invoke, clone, state._function_code(unit_0d95b9352a6d.fn____npm_cache_packages_e149b34141797f1bdf_6bcccf9efb), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "$ZodCyclicError", value_1, "$ZodCyclicError_48", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_3ee6bd47ec
        value_6 = value_6._value if not value_6._state else value_6.get()
        def value_7():
            def invoke():
                return unit_30358faf9bf1.fn____npm_cache_packages_e149b34141797f1bdf_70e79ea8ae(state)
            def clone():
                return value_7()
            return _Function(unit_30358faf9bf1.fn____npm_cache_packages_e149b34141797f1bdf_70e79ea8ae, invoke, clone, state._function_code(unit_30358faf9bf1.fn____npm_cache_packages_e149b34141797f1bdf_70e79ea8ae), (state, ))
        value_8 = value_7()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "isRecursiveSchema", value_6, "isRecursiveSchema_6434", value_8, True)
        value_10 = _Cell(value_9)
        value_11 = state.global____npm_cache_packages_e149b34141797f1bdf_3ee6bd47ec
        value_11 = value_11._value if not value_11._state else value_11.get()
        def value_12():
            def invoke():
                return unit_662d43ae8737.fn____npm_cache_packages_e149b34141797f1bdf_d3b04aa5f0(state)
            def clone():
                return value_12()
            return _Function(unit_662d43ae8737.fn____npm_cache_packages_e149b34141797f1bdf_d3b04aa5f0, invoke, clone, state._function_code(unit_662d43ae8737.fn____npm_cache_packages_e149b34141797f1bdf_d3b04aa5f0), (state, ))
        value_13 = value_12()
        value_14 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "memoizer", value_11, "memoizer_12241", value_13, True)
        value_15 = _Cell(value_14)
        value_16 = state.global____npm_cache_packages_e149b34141797f1bdf_3ee6bd47ec
        value_16 = value_16._value if not value_16._state else value_16.get()
        def value_17():
            def invoke():
                return unit_662d43ae8737.fn____npm_cache_packages_e149b34141797f1bdf_a00d832a09(state)
            def clone():
                return value_17()
            return _Function(unit_662d43ae8737.fn____npm_cache_packages_e149b34141797f1bdf_a00d832a09, invoke, clone, state._function_code(unit_662d43ae8737.fn____npm_cache_packages_e149b34141797f1bdf_a00d832a09), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "isBackEdge", value_16, "isBackEdge_12369", value_18, True)
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_5, value_10, value_15, value_20], 4)
        local_t2p_l161_56399994a4_21 = _Cell(value_21)
        value_23 = local_t2p_l161_56399994a4_21
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e2a69deb56 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e2a69deb56(state, local_t2p_l246_0cb76d6b74_0, local_t2p_l247_8ba40fafca_1, local_t2p_l248_babe08786a_2, local_t2p_l249_fdaedc4341_3, local_t2p_l250_56655f14ae_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e2a69deb56"
    if not _by_value:
        local_t2p_l246_0cb76d6b74_0 = local_t2p_l246_0cb76d6b74_0._value if not local_t2p_l246_0cb76d6b74_0._state else local_t2p_l246_0cb76d6b74_0.get()
        local_t2p_l250_56655f14ae_4 = local_t2p_l250_56655f14ae_4._value if not local_t2p_l250_56655f14ae_4._state else local_t2p_l250_56655f14ae_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2a69deb56, unit_8bbb157562b1, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2a69deb56:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2a69deb56 = True
    try:
        value_6 = local_t2p_l250_56655f14ae_4
        value_7 = local_t2p_l246_0cb76d6b74_0
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7, True)
        value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_6, value_8, "Gt", True)
        value_10 = value_9
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11, True)
        if value_12:
            value_13 = local_t2p_l250_56655f14ae_4
            local_t2p_l251_ee109d0e5e_13 = value_13
            value_15 = local_t2p_l246_0cb76d6b74_0
            value_16 = local_t2p_l251_ee109d0e5e_13
            value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_15, value_16, True)
            value_18 = local_t2p_l251_ee109d0e5e_13
            value_19 = value_18
            value_20 = value_19
        else:
            pass
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_773dc35768 = False
def fn____npm_cache_packages_e149b34141797f1bdf_773dc35768(state, local_t2p_l336_38fbb941ca_0, local_t2p_l337_e2a8cb9c5b_1, local_t2p_l338_73e917c1d2_2, local_t2p_l339_697156627f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_773dc35768"
    if not _by_value:
        local_t2p_l336_38fbb941ca_0 = local_t2p_l336_38fbb941ca_0._value if not local_t2p_l336_38fbb941ca_0._state else local_t2p_l336_38fbb941ca_0.get()
        local_t2p_l337_e2a8cb9c5b_1 = local_t2p_l337_e2a8cb9c5b_1._value if not local_t2p_l337_e2a8cb9c5b_1._state else local_t2p_l337_e2a8cb9c5b_1.get()
        local_t2p_l338_73e917c1d2_2 = local_t2p_l338_73e917c1d2_2._value if not local_t2p_l338_73e917c1d2_2._state else local_t2p_l338_73e917c1d2_2.get()
        local_t2p_l339_697156627f_3 = local_t2p_l339_697156627f_3._value if not local_t2p_l339_697156627f_3._state else local_t2p_l339_697156627f_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_773dc35768, unit_51fda80c043a, unit_9be7310ff9d5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_773dc35768:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_c as unit_9be7310ff9d5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_773dc35768 = True
    try:
        value_5 = local_t2p_l339_697156627f_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l336_38fbb941ca_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l337_e2a8cb9c5b_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l338_73e917c1d2_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l339_697156627f_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_9be7310ff9d5.fn____npm_cache_packages_e149b34141797f1bdf_21ea0864d9(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d34a614abc = False
def fn____npm_cache_packages_e149b34141797f1bdf_d34a614abc(state, local_t2p_l366_a68c10f84e_0, local_t2p_l367_14d9630820_1, local_t2p_l368_362cc58a57_2, local_t2p_l369_94f30f14f9_3, local_t2p_l370_2b87c65c33_4, local_t2p_l371_6ecd3c440e_5, local_t2p_l372_e9c71ca793_6, local_t2p_l373_fd1ef3ff75_7, local_t2p_l374_9ec5c4477e_8, local_t2p_l375_d66d67585e_9, local_t2p_l376_fb16f85676_10, local_t2p_l377_3c3776ac74_11, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d34a614abc"
    if not _by_value:
        local_t2p_l366_a68c10f84e_0 = local_t2p_l366_a68c10f84e_0._value if not local_t2p_l366_a68c10f84e_0._state else local_t2p_l366_a68c10f84e_0.get()
        local_t2p_l367_14d9630820_1 = local_t2p_l367_14d9630820_1._value if not local_t2p_l367_14d9630820_1._state else local_t2p_l367_14d9630820_1.get()
        local_t2p_l368_362cc58a57_2 = local_t2p_l368_362cc58a57_2._value if not local_t2p_l368_362cc58a57_2._state else local_t2p_l368_362cc58a57_2.get()
        local_t2p_l369_94f30f14f9_3 = local_t2p_l369_94f30f14f9_3._value if not local_t2p_l369_94f30f14f9_3._state else local_t2p_l369_94f30f14f9_3.get()
        local_t2p_l370_2b87c65c33_4 = local_t2p_l370_2b87c65c33_4._value if not local_t2p_l370_2b87c65c33_4._state else local_t2p_l370_2b87c65c33_4.get()
        local_t2p_l371_6ecd3c440e_5 = local_t2p_l371_6ecd3c440e_5._value if not local_t2p_l371_6ecd3c440e_5._state else local_t2p_l371_6ecd3c440e_5.get()
        local_t2p_l372_e9c71ca793_6 = local_t2p_l372_e9c71ca793_6._value if not local_t2p_l372_e9c71ca793_6._state else local_t2p_l372_e9c71ca793_6.get()
        local_t2p_l376_fb16f85676_10 = local_t2p_l376_fb16f85676_10._value if not local_t2p_l376_fb16f85676_10._state else local_t2p_l376_fb16f85676_10.get()
        local_t2p_l377_3c3776ac74_11 = local_t2p_l377_3c3776ac74_11._value if not local_t2p_l377_3c3776ac74_11._state else local_t2p_l377_3c3776ac74_11.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d34a614abc, unit_0901f13d1704, unit_232313f05355, unit_2b68c174cbd6, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5ab74dba4ee6, unit_73e301235121, unit_7b3fe7ddb961, unit_8b34cb6ffd73, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_cad46ea5357d, unit_d79bc5f7d0bd, unit_dc97b9edc751, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d34a614abc:
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_b as unit_0901f13d1704
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_7 as unit_2b68c174cbd6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_1 as unit_5ab74dba4ee6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_d as unit_cad46ea5357d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_3 as unit_dc97b9edc751
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d34a614abc = True
    try:
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "input", False, True)
        local_t2p_l378_4cbf8bf8ea_13 = value_13
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "state", True, True)
        local_t2p_l379_bc5cb47596_15 = value_15
        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "bucket", True, True)
        local_t2p_l380_2a14d53fa9_17 = value_17
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "hit", False, True)
        local_t2p_l381_1f63369ed3_19 = value_19
        value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "depth", False, True)
        local_t2p_l382_eec980ca0d_21 = value_21
        value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
        local_t2p_l383_c3ad26a57c_23 = value_23
        value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "entry", False, True)
        local_t2p_l384_0b8bfe78f7_25 = value_25
        value_27 = local_t2p_l367_14d9630820_1
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27, True)
        value_29 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_28, value_29, True)
        value_31 = value_30
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_32, True)
        if value_33:
            value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "walked", False, True)
            local_t2p_l385_56d5c46ce1_34 = value_34
            value_36 = local_t2p_l385_56d5c46ce1_34
            def value_37():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_f463f8a4a7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_37()
                return _Function(unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_f463f8a4a7, invoke, clone, state._function_code(unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_f463f8a4a7), (state, ))
            value_38 = value_37()
            value_39 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_memoizer_js:996", "isRecursive", 3.0, "function isRecursive(inst, stack, resolve) {\n    const cached = recursive.get(inst);\n    if (cached !== undefined)\n        return cached ? PROVEN : NONE;\n    // Relative to the walk in progress, so not cached.\n    if (stack.has(inst))\n        return PROVEN;\n    stack.add(inst);\n    let result = NONE;\n    const check = (child) => {\n        if (result !== PROVEN && child?._zod) {\n            const answer = isRecursive(child, stack, resolve);\n            if (answer > result)\n                result = answer;\n        }\n    };\n    // `Reflect.ownKeys` rather than `Object.keys`, so a cycle through a declared symbol key is still seen\n    const shape = (sh, spread) => {\n        let answer = NONE;\n        for (const key of Reflect.ownKeys(sh)) {\n            const desc = Object.getOwnPropertyDescriptor(sh, key);\n            // an object resolves its shape by spread, so a key it does not enumerate is never parsed; `z.properties` reads every own key and so keeps them all\n            if (spread && !desc.enumerable)\n                continue;\n            // resolving runs user code, and a factory mints a fresh subtree per read, so an edge the walk can't follow counts as a cycle\n            const child = desc.get ? ASSUMED : desc.value?._zod ? isRecursive(desc.value, stack, resolve) : NONE;\n            if (child > answer)\n                answer = child;\n        }\n        return answer;\n    };\n    const merge = (answer) => {\n        if (answer > result)\n            result = answer;\n    };\n    const def = inst._zod.def;\n    const kind = def.type;\n    switch (kind) {\n        case \"object\": {\n            const raw = util.rawShape(def);\n            // a def with no raw shape answers `shape` from an accessor of its own, and running that can mint a whole fresh subtree\n            merge(raw ? shape(raw, true) : ASSUMED);\n            check(def.catchall);\n            break;\n        }\n        case \"array\":\n            check(def.element);\n            break;\n        case \"tuple\":\n            for (const el of def.items)\n                check(el);\n            check(def.rest);\n            break;\n        case \"record\":\n        case \"map\":\n            check(def.keyType);\n            check(def.valueType);\n            break;\n        case \"set\":\n            check(def.valueType);\n            break;\n        case \"union\":\n            for (const el of def.options)\n                check(el);\n            break;\n        case \"intersection\":\n            check(def.left);\n            check(def.right);\n            break;\n        case \"optional\":\n        case \"nullable\":\n        case \"default\":\n        case \"prefault\":\n        case \"catch\":\n        case \"readonly\":\n        case \"nonoptional\":\n        case \"promise\":\n        case \"success\":\n            check(def.innerType);\n            break;\n        case \"pipe\":\n            check(def.in);\n            check(def.out);\n            break;\n        case \"function\":\n            check(def.input);\n            check(def.output);\n            break;\n        // `$ZodLazy` caches its inner on the def, so a resolved edge is followed exactly\n        case \"lazy\": {\n            const inner = def._cachedInner ?? (resolve ? inst._zod.innerType : undefined);\n            // walked with resolution off: one hop sees past the deferral, and a lazy that yields only another unresolved lazy is generative, so it stops there\n            merge(inner ? isRecursive(inner, stack, false) : ASSUMED);\n            break;\n        }\n        // a leaf by choice: `parts` are regex fragments, not data positions\n        case \"template_literal\":\n        // leaves\n        case \"string\":\n        case \"number\":\n        case \"int\":\n        case \"boolean\":\n        case \"bigint\":\n        case \"symbol\":\n        case \"undefined\":\n        case \"null\":\n        case \"void\":\n        case \"never\":\n        case \"any\":\n        case \"unknown\":\n        case \"date\":\n        case \"nan\":\n        case \"enum\":\n        case \"literal\":\n        case \"file\":\n        case \"transform\":\n        case \"custom\":\n            break;\n        default: {\n            // a new built-in kind becomes a compile error here\n            kind;\n            // a user-defined kind can still hold children, and only its author knows where, so fall back to scanning the def — skipping accessors, since reading one can run user code\n            for (const key in def) {\n                const desc = Object.getOwnPropertyDescriptor(def, key);\n                if (!desc || desc.get)\n                    continue;\n                const value = desc.value;\n                if (!value || typeof value !== \"object\")\n                    continue;\n                if (value._zod)\n                    check(value);\n                else if (Array.isArray(value))\n                    for (const el of value)\n                        check(el);\n            }\n        }\n    }\n    stack.delete(inst);\n    return settle(inst, result);\n}", True, True, value_38, True)
            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_41 = local_t2p_l366_a68c10f84e_0
            value_42 = _Cell(value_41)
            value_43 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
            value_44 = _Vector([], 0)
            local_t2p_l386_24bcf44e94_44 = _Cell(value_44)
            value_46 = local_t2p_l386_24bcf44e94_44
            value_47 = value_46
            value_48 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_43, value_47, True)
            value_49 = _Cell(value_48)
            value_50 = False
            value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_50,))
            value_52 = _Cell(value_51)
            value_53 = _Vector([value_42, value_49, value_52], 3)
            local_t2p_l387_4172b1a838_53 = _Cell(value_53)
            value_55 = local_t2p_l387_4172b1a838_53
            value_56 = value_55
            value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_39, value_40, value_56, "isRecursive", True, True)
            value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_36, value_57, True)
            value_59 = local_t2p_l385_56d5c46ce1_34
            value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59, True)
            value_61 = state.global____npm_cache_packages_e149b34141797f1bdf_39a64324ee
            value_61 = value_61._value if not value_61._state else value_61.get()
            value_62 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_61, "NONE", True)
            value_63 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_60, value_62, True)
            value_64 = value_63
            value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_64,))
            value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_65, True)
            if value_66:
                value_67 = local_t2p_l366_a68c10f84e_0
                value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_67, "_zod", True)
                local_t2p_l388_6f31287587_68 = value_68
                value_70 = "parse"
                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
                local_t2p_l389_3da7494dc8_71 = value_71
                value_73 = local_t2p_l371_6ecd3c440e_5
                value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73, True)
                local_t2p_l390_a7b6cdc305_74 = value_74
                value_76 = local_t2p_l388_6f31287587_68
                value_77 = local_t2p_l389_3da7494dc8_71
                value_78 = local_t2p_l390_a7b6cdc305_74
                value_79 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_76, value_77, value_78, True, True)
                value_80 = local_t2p_l390_a7b6cdc305_74
                value_81 = value_80
                value_82 = value_81
                value_83 = local_t2p_l366_a68c10f84e_0
                value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_83, "_zod", True)
                value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_84, "run", True)
                value_86 = local_t2p_l372_e9c71ca793_6
                value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86, True)
                value_88 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_85, value_87, True)
                value_89 = value_88
                value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_89,))
                value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_90, True)
                if value_91:
                    value_92 = local_t2p_l366_a68c10f84e_0
                    value_93 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_92, "_zod", True)
                    local_t2p_l391_0a6d4143c5_93 = value_93
                    value_95 = "run"
                    value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
                    local_t2p_l392_0156687b58_96 = value_96
                    value_98 = local_t2p_l371_6ecd3c440e_5
                    value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_98, True)
                    local_t2p_l393_684f42a4bb_99 = value_99
                    value_101 = local_t2p_l391_0a6d4143c5_93
                    value_102 = local_t2p_l392_0156687b58_96
                    value_103 = local_t2p_l393_684f42a4bb_99
                    value_104 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_101, value_102, value_103, True, True)
                    value_105 = local_t2p_l393_684f42a4bb_99
                    value_106 = value_105
                    value_107 = value_106
                else:
                    pass
                value_108 = local_t2p_l371_6ecd3c440e_5
                value_109 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_108, True)
                value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_111 = local_t2p_l376_fb16f85676_10
                value_112 = _Cell(value_111)
                value_113 = local_t2p_l377_3c3776ac74_11
                value_114 = _Cell(value_113)
                value_115 = _Vector([value_112, value_114], 2)
                local_t2p_l394_ee865972b1_115 = _Cell(value_115)
                value_117 = local_t2p_l394_ee865972b1_115
                value_118 = value_117
                value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_109, value_110, value_118, "base", True, True)
                return value_119
            else:
                pass
            value_120 = local_t2p_l385_56d5c46ce1_34
            value_121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_120, True)
            value_122 = state.global____npm_cache_packages_e149b34141797f1bdf_7c7ebd1d91
            value_122 = value_122._value if not value_122._state else value_122.get()
            value_123 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_122, "PROVEN", True)
            value_124 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_121, value_123, True)
            value_125 = value_124
            value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_125,))
            local_t2p_l395_a63f6b0a08_126 = value_126
            value_128 = local_t2p_l395_a63f6b0a08_126
            value_129 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_128, True)
            if value_129:
                value_131 = local_t2p_l395_a63f6b0a08_126
                value_130 = value_131
            else:
                value_132 = local_t2p_l368_362cc58a57_2
                value_133 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_132, True)
                value_130 = value_133
            value_134 = value_130
            value_135 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_134, True)
            if value_135:
                value_136 = True
                value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_136,))
                local_t2p_l396_9ca710b6bd_137 = value_137
                value_139 = local_t2p_l367_14d9630820_1
                value_140 = local_t2p_l396_9ca710b6bd_137
                value_141 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_139, value_140, True)
                value_142 = local_t2p_l396_9ca710b6bd_137
                value_143 = value_142
                value_144 = value_143
            else:
                value_145 = True
                value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_145,))
                local_t2p_l397_42544d1d8d_146 = value_146
                value_148 = local_t2p_l368_362cc58a57_2
                value_149 = local_t2p_l397_42544d1d8d_146
                value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_148, value_149, True)
                value_151 = local_t2p_l397_42544d1d8d_146
                value_152 = value_151
                value_153 = value_152
        else:
            pass
        value_154 = local_t2p_l378_4cbf8bf8ea_13
        value_155 = local_t2p_l376_fb16f85676_10
        value_156 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_155, "value", True)
        value_157 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_154, value_156, True)
        def value_158():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_dc97b9edc751.fn____npm_cache_packages_e149b34141797f1bdf_94e06c4ff4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_158()
            return _Function(unit_dc97b9edc751.fn____npm_cache_packages_e149b34141797f1bdf_94e06c4ff4, invoke, clone, state._function_code(unit_dc97b9edc751.fn____npm_cache_packages_e149b34141797f1bdf_94e06c4ff4), (state, ))
        value_159 = value_158()
        value_160 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_memoizer_js:401", "isRef", 1.0, "function isRef(value) {\n    return value !== null && typeof value === \"object\";\n}", True, True, value_159, True)
        value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_162 = local_t2p_l378_4cbf8bf8ea_13
        value_163 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_162, True)
        value_164 = _Cell(value_163)
        value_165 = _Vector([value_164], 1)
        local_t2p_l398_6356d2a8f4_165 = _Cell(value_165)
        value_167 = local_t2p_l398_6356d2a8f4_165
        value_168 = value_167
        value_169 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_160, value_161, value_168, "isRef", True, True)
        value_170 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_169, True)
        value_171 = not (value_170)
        value_172 = value_171
        value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_172,))
        value_174 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_173, True)
        if value_174:
            value_175 = local_t2p_l371_6ecd3c440e_5
            value_176 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_175, True)
            value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_178 = local_t2p_l376_fb16f85676_10
            value_179 = _Cell(value_178)
            value_180 = local_t2p_l377_3c3776ac74_11
            value_181 = _Cell(value_180)
            value_182 = _Vector([value_179, value_181], 2)
            local_t2p_l399_3667e9a70a_182 = _Cell(value_182)
            value_184 = local_t2p_l399_3667e9a70a_182
            value_185 = value_184
            value_186 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_176, value_177, value_185, "base", True, True)
            return value_186
        else:
            pass
        value_187 = local_t2p_l379_bc5cb47596_15
        value_188 = local_t2p_l377_3c3776ac74_11
        value_189 = state.global____npm_cache_packages_e149b34141797f1bdf_8b7296fc35
        value_189 = value_189._value if not value_189._state else value_189.get()
        value_190 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_189, "STATE", True)
        value_191 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_188, value_190, True)
        value_192 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_187, value_191, True)
        value_193 = local_t2p_l379_bc5cb47596_15
        value_194 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_193, True)
        value_195 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_194, True)
        value_196 = not (value_195)
        value_197 = value_196
        value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_197,))
        value_199 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_198, True)
        if value_199:
            value_200 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l400_502dc902b0_200 = value_200
            value_202 = local_t2p_l400_502dc902b0_200
            value_203 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "WeakMap", True, True)
            value_204 = _Vector([], 0)
            local_t2p_l401_708029a851_204 = _Cell(value_204)
            value_206 = local_t2p_l401_708029a851_204
            value_207 = value_206
            value_208 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_203, value_207, True)
            value_209 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_202, "buckets", value_208, True)
            value_210 = local_t2p_l400_502dc902b0_200
            value_211 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
            value_212 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_210, "backEdges", value_211, True)
            value_213 = local_t2p_l400_502dc902b0_200
            value_214 = value_213
            local_t2p_l402_f15f260e94_214 = value_214
            value_216 = local_t2p_l379_bc5cb47596_15
            value_217 = local_t2p_l402_f15f260e94_214
            value_218 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_216, value_217, True)
            value_219 = local_t2p_l402_f15f260e94_214
            value_220 = value_219
            value_221 = value_220
            value_222 = local_t2p_l377_3c3776ac74_11
            local_t2p_l403_6b35d8057f_222 = value_222
            value_224 = state.global____npm_cache_packages_e149b34141797f1bdf_8b7296fc35
            value_224 = value_224._value if not value_224._state else value_224.get()
            value_225 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_224, "STATE", True)
            local_t2p_l404_5f22ac6c13_225 = value_225
            value_227 = local_t2p_l379_bc5cb47596_15
            value_228 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_227, True)
            local_t2p_l405_1e5446f27f_228 = value_228
            value_230 = local_t2p_l403_6b35d8057f_222
            value_231 = local_t2p_l404_5f22ac6c13_225
            value_232 = local_t2p_l405_1e5446f27f_228
            value_233 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_230, value_231, value_232, True, True)
            value_234 = local_t2p_l405_1e5446f27f_228
            value_235 = value_234
            value_236 = value_235
        else:
            pass
        value_237 = local_t2p_l380_2a14d53fa9_17
        value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_239 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_237, value_238, True)
        value_240 = local_t2p_l369_94f30f14f9_3
        value_241 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_240, True)
        value_242 = local_t2p_l377_3c3776ac74_11
        value_243 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_241, value_242, True)
        value_244 = value_243
        value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_244,))
        value_246 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_245, True)
        if value_246:
            value_247 = local_t2p_l370_2b87c65c33_4
            value_248 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_247, True)
            local_t2p_l406_d8306e591d_248 = value_248
            value_250 = local_t2p_l380_2a14d53fa9_17
            value_251 = local_t2p_l406_d8306e591d_248
            value_252 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_250, value_251, True)
            value_253 = local_t2p_l406_d8306e591d_248
            value_254 = value_253
            value_255 = value_254
        else:
            def value_256():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_0901f13d1704.fn____npm_cache_packages_e149b34141797f1bdf_df8ba44224(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_256()
                return _Function(unit_0901f13d1704.fn____npm_cache_packages_e149b34141797f1bdf_df8ba44224, invoke, clone, state._function_code(unit_0901f13d1704.fn____npm_cache_packages_e149b34141797f1bdf_df8ba44224), (state, ))
            value_257 = value_256()
            value_258 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_memoizer_js:6661", "bucketFor", 2.0, "function bucketFor(state, inst) {\n    let bucket = state.buckets.get(inst);\n    if (!bucket) {\n        bucket = new WeakMap();\n        state.buckets.set(inst, bucket);\n    }\n    return bucket;\n}", True, True, value_257, True)
            value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_260 = local_t2p_l379_bc5cb47596_15
            value_261 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_260, True)
            value_262 = _Cell(value_261)
            value_263 = local_t2p_l366_a68c10f84e_0
            value_264 = _Cell(value_263)
            value_265 = _Vector([value_262, value_264], 2)
            local_t2p_l407_abe4c55afc_265 = _Cell(value_265)
            value_267 = local_t2p_l407_abe4c55afc_265
            value_268 = value_267
            value_269 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_258, value_259, value_268, "bucketFor", True, True)
            local_t2p_l408_0278637f05_269 = value_269
            value_271 = local_t2p_l380_2a14d53fa9_17
            value_272 = local_t2p_l408_0278637f05_269
            value_273 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_271, value_272, True)
            value_274 = local_t2p_l408_0278637f05_269
            value_275 = value_274
            value_276 = value_275
            value_277 = local_t2p_l377_3c3776ac74_11
            local_t2p_l409_9f61996219_277 = value_277
            value_279 = local_t2p_l369_94f30f14f9_3
            value_280 = local_t2p_l409_9f61996219_277
            value_281 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_279, value_280, True)
            value_282 = local_t2p_l409_9f61996219_277
            value_283 = value_282
            value_284 = value_283
            value_285 = local_t2p_l380_2a14d53fa9_17
            value_286 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_285, True)
            local_t2p_l410_988862de5b_286 = value_286
            value_288 = local_t2p_l370_2b87c65c33_4
            value_289 = local_t2p_l410_988862de5b_286
            value_290 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_288, value_289, True)
            value_291 = local_t2p_l410_988862de5b_286
            value_292 = value_291
            value_293 = value_292
        value_294 = local_t2p_l381_1f63369ed3_19
        value_295 = local_t2p_l380_2a14d53fa9_17
        value_296 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_295, True)
        local_t2p_l411_d1da75cbbd_296 = value_296
        value_298 = local_t2p_l411_d1da75cbbd_296
        value_299 = "get"
        value_300 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_299,))
        value_301 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_298, value_300, True)
        local_t2p_l412_d6f2a82f83_301 = value_301
        value_303 = local_t2p_l411_d1da75cbbd_296
        value_304 = local_t2p_l412_d6f2a82f83_301
        value_305 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_303, value_304, True)
        local_t2p_l413_db0194291d_305 = value_305
        value_307 = local_t2p_l413_db0194291d_305
        value_308 = local_t2p_l411_d1da75cbbd_296
        value_309 = local_t2p_l412_d6f2a82f83_301
        value_310 = local_t2p_l378_4cbf8bf8ea_13
        value_311 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_310, True)
        value_312 = _Cell(value_311)
        value_313 = _Vector([value_312], 1)
        local_t2p_l414_2e85eb511f_313 = _Cell(value_313)
        value_315 = local_t2p_l414_2e85eb511f_313
        value_316 = value_315
        value_317 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_307, value_308, value_309, value_316, True)
        value_318 = value_317
        value_319 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_294, value_318, True)
        value_320 = local_t2p_l381_1f63369ed3_19
        value_321 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_320, True)
        value_322 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_321, True)
        if value_322:
            value_323 = local_t2p_l376_fb16f85676_10
            local_t2p_l415_301f0c8f2d_323 = value_323
            value_325 = "value"
            value_326 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_325,))
            local_t2p_l416_80449e707c_326 = value_326
            value_328 = local_t2p_l381_1f63369ed3_19
            value_329 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_328, True)
            value_330 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_329, "value", True)
            local_t2p_l417_d86c330bbb_330 = value_330
            value_332 = local_t2p_l415_301f0c8f2d_323
            value_333 = local_t2p_l416_80449e707c_326
            value_334 = local_t2p_l417_d86c330bbb_330
            value_335 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_332, value_333, value_334, True, True)
            value_336 = local_t2p_l417_d86c330bbb_330
            value_337 = value_336
            value_338 = value_337
            value_339 = local_t2p_l381_1f63369ed3_19
            value_340 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_339, True)
            value_341 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_340, "issues", True)
            value_342 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_341, True)
            if value_342:
                value_343 = local_t2p_l381_1f63369ed3_19
                value_344 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_343, True)
                value_345 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_344, "issues", True)
                value_346 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_345, "length", True)
                value_347 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_346, True)
                if value_347:
                    value_348 = local_t2p_l376_fb16f85676_10
                    value_349 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_348, "issues", True)
                    local_t2p_l418_86f5d81ddc_349 = value_349
                    value_351 = local_t2p_l418_86f5d81ddc_349
                    value_352 = "push"
                    value_353 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_352,))
                    value_354 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_351, value_353, True)
                    local_t2p_l419_2e543eb58d_354 = value_354
                    value_356 = local_t2p_l418_86f5d81ddc_349
                    value_357 = local_t2p_l419_2e543eb58d_354
                    value_358 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_356, value_357, True)
                    local_t2p_l420_2323411c5e_358 = value_358
                    value_360 = local_t2p_l420_2323411c5e_358
                    value_361 = local_t2p_l418_86f5d81ddc_349
                    value_362 = local_t2p_l419_2e543eb58d_354
                    value_363 = _Vector([], 0)
                    local_t2p_l421_8683cd7679_363 = _Cell(value_363)
                    value_365 = local_t2p_l421_8683cd7679_363
                    def value_366():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_5ab74dba4ee6.fn____npm_cache_packages_e149b34141797f1bdf_5720b69d24(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_366()
                        return _Function(unit_5ab74dba4ee6.fn____npm_cache_packages_e149b34141797f1bdf_5720b69d24, invoke, clone, state._function_code(unit_5ab74dba4ee6.fn____npm_cache_packages_e149b34141797f1bdf_5720b69d24), (state, ))
                    value_367 = value_366()
                    value_368 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_memoizer_js:574", "cloneIssues", 1.0, "function cloneIssues(issues) {\n    return issues.map((iss) => (iss.path ? { ...iss, path: iss.path.slice() } : { ...iss }));\n}", True, True, value_367, True)
                    value_369 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_370 = local_t2p_l381_1f63369ed3_19
                    value_371 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_370, True)
                    value_372 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_371, "issues", True)
                    value_373 = _Cell(value_372)
                    value_374 = _Vector([value_373], 1)
                    local_t2p_l422_e0d8907585_374 = _Cell(value_374)
                    value_376 = local_t2p_l422_e0d8907585_374
                    value_377 = value_376
                    value_378 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_368, value_369, value_377, "cloneIssues", True, True)
                    value_379 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_365, value_378, True)
                    value_380 = local_t2p_l421_8683cd7679_363
                    value_381 = value_380
                    value_382 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_360, value_361, value_362, value_381, True)
                    value_383 = value_382
                else:
                    pass
            else:
                value_384 = local_t2p_l376_fb16f85676_10
                local_t2p_l423_fc274b76e1_384 = value_384
                value_386 = "memo"
                value_387 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_386,))
                local_t2p_l424_7b20a309d4_387 = value_387
                value_389 = True
                value_390 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_389,))
                local_t2p_l425_ecf64a3b95_390 = value_390
                value_392 = local_t2p_l423_fc274b76e1_384
                value_393 = local_t2p_l424_7b20a309d4_387
                value_394 = local_t2p_l425_ecf64a3b95_390
                value_395 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_392, value_393, value_394, True, True)
                value_396 = local_t2p_l425_ecf64a3b95_390
                value_397 = value_396
                value_398 = value_397
                value_399 = local_t2p_l379_bc5cb47596_15
                value_400 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_399, True)
                value_401 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_400, "backEdges", True)
                local_t2p_l426_7af04a8f4d_401 = value_401
                value_403 = local_t2p_l426_7af04a8f4d_401
                value_404 = value_403.tag
                value_405 = value_404 == 0
                value_406 = value_405
                if not value_405:
                    value_407 = local_t2p_l426_7af04a8f4d_401
                    value_408 = value_407.tag
                    value_409 = value_408 == 1
                    value_406 = value_409
                if value_406:
                    value_411 = local_t2p_l379_bc5cb47596_15
                    value_412 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_411, True)
                    local_t2p_l427_7597dba74e_412 = value_412
                    value_414 = "backEdges"
                    value_415 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_414,))
                    local_t2p_l428_bb839307d8_415 = value_415
                    value_417 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "WeakSet", True, True)
                    value_418 = _Vector([], 0)
                    local_t2p_l429_566fb868c4_418 = _Cell(value_418)
                    value_420 = local_t2p_l429_566fb868c4_418
                    value_421 = value_420
                    value_422 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_417, value_421, True)
                    local_t2p_l430_688a88d892_422 = value_422
                    value_424 = local_t2p_l427_7597dba74e_412
                    value_425 = local_t2p_l428_bb839307d8_415
                    value_426 = local_t2p_l430_688a88d892_422
                    value_427 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_424, value_425, value_426, True, True)
                    value_428 = local_t2p_l430_688a88d892_422
                    value_429 = value_428
                    value_430 = value_429
                    value_410 = value_430
                else:
                    value_431 = local_t2p_l426_7af04a8f4d_401
                    value_410 = value_431
                value_432 = value_410
                value_433 = local_t2p_l379_bc5cb47596_15
                value_434 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_433, True)
                value_435 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_434, "backEdges", True)
                local_t2p_l431_a3c7a6ae7b_435 = value_435
                value_437 = local_t2p_l431_a3c7a6ae7b_435
                value_438 = "add"
                value_439 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_438,))
                value_440 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_437, value_439, True)
                local_t2p_l432_a407c87dff_440 = value_440
                value_442 = local_t2p_l431_a3c7a6ae7b_435
                value_443 = local_t2p_l432_a407c87dff_440
                value_444 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_442, value_443, True)
                local_t2p_l433_9754cc4ce1_444 = value_444
                value_446 = local_t2p_l433_9754cc4ce1_444
                value_447 = local_t2p_l431_a3c7a6ae7b_435
                value_448 = local_t2p_l432_a407c87dff_440
                value_449 = local_t2p_l381_1f63369ed3_19
                value_450 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_449, True)
                value_451 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_450, "value", True)
                value_452 = _Cell(value_451)
                value_453 = _Vector([value_452], 1)
                local_t2p_l434_82ee72bd7a_453 = _Cell(value_453)
                value_455 = local_t2p_l434_82ee72bd7a_453
                value_456 = value_455
                value_457 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_446, value_447, value_448, value_456, True)
                value_458 = value_457
            value_459 = local_t2p_l376_fb16f85676_10
            return value_459
        else:
            pass
        value_460 = local_t2p_l380_2a14d53fa9_17
        value_461 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_460, True)
        local_t2p_l435_db9aa165d2_461 = value_461
        value_463 = state.global____npm_cache_packages_e149b34141797f1bdf_6552f6bd2f
        value_463 = value_463._value if not value_463._state else value_463.get()
        value_464 = local_t2p_l435_db9aa165d2_461
        value_465 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleAssign_8091____8a03ad5090(state, value_463, value_464, False, True)
        value_466 = local_t2p_l435_db9aa165d2_461
        value_467 = value_466
        value_468 = value_467
        value_469 = local_t2p_l382_eec980ca0d_21
        value_470 = state.global____npm_cache_packages_e149b34141797f1bdf_bc46d7bcad
        value_470 = value_470._value if not value_470._state else value_470.get()
        value_471 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_470, "open", True)
        value_472 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_471, "length", True)
        value_473 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_469, value_472, True)
        value_474 = local_t2p_l383_c3ad26a57c_23
        value_475 = local_t2p_l371_6ecd3c440e_5
        value_476 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_475, True)
        value_477 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_478 = local_t2p_l376_fb16f85676_10
        value_479 = _Cell(value_478)
        value_480 = local_t2p_l377_3c3776ac74_11
        value_481 = _Cell(value_480)
        value_482 = _Vector([value_479, value_481], 2)
        local_t2p_l436_f9299e6a57_482 = _Cell(value_482)
        value_484 = local_t2p_l436_f9299e6a57_482
        value_485 = value_484
        value_486 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_476, value_477, value_485, "base", True, True)
        value_487 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_474, value_486, True)
        value_488 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        local_t2p_l437_889804e607_488 = value_488
        value_490 = state.global____npm_cache_packages_e149b34141797f1bdf_6552f6bd2f
        value_490 = value_490._value if not value_490._state else value_490.get()
        value_491 = local_t2p_l437_889804e607_488
        value_492 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleAssign_8091____8a03ad5090(state, value_490, value_491, False, True)
        value_493 = local_t2p_l437_889804e607_488
        value_494 = value_493
        value_495 = value_494
        value_496 = local_t2p_l384_0b8bfe78f7_25
        value_497 = state.global____npm_cache_packages_e149b34141797f1bdf_bc46d7bcad
        value_497 = value_497._value if not value_497._state else value_497.get()
        value_498 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_497, "open", True)
        value_499 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_498, "length", True)
        value_500 = local_t2p_l382_eec980ca0d_21
        value_501 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_500, True)
        value_502 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_499, value_501, "Gt", True)
        value_503 = value_502
        value_504 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_503,))
        value_505 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_504, True)
        if value_505:
            value_507 = state.global____npm_cache_packages_e149b34141797f1bdf_bc46d7bcad
            value_507 = value_507._value if not value_507._state else value_507.get()
            value_508 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_507, "open", True)
            local_t2p_l438_aa2616c465_508 = value_508
            value_510 = local_t2p_l438_aa2616c465_508
            value_511 = "pop"
            value_512 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_511,))
            value_513 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_510, value_512, True)
            local_t2p_l439_3c123da189_513 = value_513
            value_515 = local_t2p_l438_aa2616c465_508
            value_516 = local_t2p_l439_3c123da189_513
            value_517 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_515, value_516, True)
            local_t2p_l440_8d797c0d3a_517 = value_517
            value_519 = local_t2p_l440_8d797c0d3a_517
            value_520 = local_t2p_l438_aa2616c465_508
            value_521 = local_t2p_l439_3c123da189_513
            value_522 = _Vector([], 0)
            local_t2p_l441_8510a59661_522 = _Cell(value_522)
            value_524 = local_t2p_l441_8510a59661_522
            value_525 = value_524
            value_526 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_519, value_520, value_521, value_525, True)
            value_527 = value_526
            value_506 = value_527
        else:
            value_528 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
            value_506 = value_528
        value_529 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_496, value_506, True)
        value_530 = local_t2p_l383_c3ad26a57c_23
        value_531 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_530, True)
        value_532 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
        value_533 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_531, value_532, True)
        value_534 = value_533
        value_535 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_534,))
        value_536 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_535, True)
        if value_536:
            value_537 = local_t2p_l383_c3ad26a57c_23
            value_538 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_537, True)
            local_t2p_l442_981916214f_538 = value_538
            value_540 = local_t2p_l442_981916214f_538
            value_541 = "then"
            value_542 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_541,))
            value_543 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_540, value_542, True)
            local_t2p_l443_7cdff1acde_543 = value_543
            value_545 = local_t2p_l442_981916214f_538
            value_546 = local_t2p_l443_7cdff1acde_543
            value_547 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_545, value_546, True)
            local_t2p_l444_0c7325cf67_547 = value_547
            value_549 = local_t2p_l444_0c7325cf67_547
            value_550 = local_t2p_l442_981916214f_538
            value_551 = local_t2p_l443_7cdff1acde_543
            value_552 = local_t2p_l384_0b8bfe78f7_25
            value_553 = _Cell(value_552)
            def value_554(capture0):
                def invoke(argument1, argument2, argument3, argument4):
                    return unit_cad46ea5357d.fn____npm_cache_packages_e149b34141797f1bdf_6af560f31a(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                def clone():
                    value_555 = capture0._value if not capture0._state else capture0.get()
                    value_556 = _Cell(value_555)
                    return value_554(value_556)
                return _Function(unit_cad46ea5357d.fn____npm_cache_packages_e149b34141797f1bdf_6af560f31a, invoke, clone, state._function_code(unit_cad46ea5357d.fn____npm_cache_packages_e149b34141797f1bdf_6af560f31a), (state, capture0,))
            value_557 = value_554(value_553)
            value_558 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(r) => {\n                        if (entry)\n                            entry.issues = r.issues.length ? cloneIssues(r.issues) : NO_ISSUES;\n                        return r;\n                    }", False, True, value_557, True)
            value_559 = _Cell(value_558)
            value_560 = _Vector([value_559], 1)
            local_t2p_l445_8af2c7bced_560 = _Cell(value_560)
            value_562 = local_t2p_l445_8af2c7bced_560
            value_563 = value_562
            value_564 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_549, value_550, value_551, value_563, True)
            value_565 = value_564
            return value_565
        else:
            pass
        value_566 = local_t2p_l384_0b8bfe78f7_25
        value_567 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_566, True)
        value_568 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_567, True)
        if value_568:
            value_569 = local_t2p_l384_0b8bfe78f7_25
            value_570 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_569, True)
            local_t2p_l446_a340583acc_570 = value_570
            value_572 = "issues"
            value_573 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_572,))
            local_t2p_l447_55e12650b7_573 = value_573
            value_575 = local_t2p_l383_c3ad26a57c_23
            value_576 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_575, True)
            value_577 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_576, "issues", True)
            value_578 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_577, "length", True)
            value_579 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_578, True)
            if value_579:
                def value_581():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_5ab74dba4ee6.fn____npm_cache_packages_e149b34141797f1bdf_5720b69d24(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_581()
                    return _Function(unit_5ab74dba4ee6.fn____npm_cache_packages_e149b34141797f1bdf_5720b69d24, invoke, clone, state._function_code(unit_5ab74dba4ee6.fn____npm_cache_packages_e149b34141797f1bdf_5720b69d24), (state, ))
                value_582 = value_581()
                value_583 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_memoizer_js:574", "cloneIssues", 1.0, "function cloneIssues(issues) {\n    return issues.map((iss) => (iss.path ? { ...iss, path: iss.path.slice() } : { ...iss }));\n}", True, True, value_582, True)
                value_584 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_585 = local_t2p_l383_c3ad26a57c_23
                value_586 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_585, True)
                value_587 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_586, "issues", True)
                value_588 = _Cell(value_587)
                value_589 = _Vector([value_588], 1)
                local_t2p_l448_5962b1b3fa_589 = _Cell(value_589)
                value_591 = local_t2p_l448_5962b1b3fa_589
                value_592 = value_591
                value_593 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_583, value_584, value_592, "cloneIssues", True, True)
                value_580 = value_593
            else:
                value_594 = state.global____npm_cache_packages_e149b34141797f1bdf_8bfef3d2e9
                value_594 = value_594._value if not value_594._state else value_594.get()
                value_595 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_594, "NO_ISSUES", True)
                value_580 = value_595
            local_t2p_l449_a4336b834a_595 = value_580
            value_597 = local_t2p_l446_a340583acc_570
            value_598 = local_t2p_l447_55e12650b7_573
            value_599 = local_t2p_l449_a4336b834a_595
            value_600 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_597, value_598, value_599, True, True)
            value_601 = local_t2p_l449_a4336b834a_595
            value_602 = value_601
            value_603 = value_602
        else:
            pass
        value_604 = local_t2p_l383_c3ad26a57c_23
        value_605 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_604, True)
        return value_605
        value_606 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_606
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3db7d6d4ae = False
def fn____npm_cache_packages_e149b34141797f1bdf_3db7d6d4ae(state, local_t2p_l510_f728cb540b_0, local_t2p_l511_fda375da5f_1, local_t2p_l512_06d1e42187_2, local_t2p_l513_e75f8ec5d5_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3db7d6d4ae"
    if not _by_value:
        local_t2p_l510_f728cb540b_0 = local_t2p_l510_f728cb540b_0._value if not local_t2p_l510_f728cb540b_0._state else local_t2p_l510_f728cb540b_0.get()
        local_t2p_l511_fda375da5f_1 = local_t2p_l511_fda375da5f_1._value if not local_t2p_l511_fda375da5f_1._state else local_t2p_l511_fda375da5f_1.get()
        local_t2p_l513_e75f8ec5d5_3 = local_t2p_l513_e75f8ec5d5_3._value if not local_t2p_l513_e75f8ec5d5_3._state else local_t2p_l513_e75f8ec5d5_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3db7d6d4ae, unit_51fda80c043a, unit_7f73d511dcbf
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3db7d6d4ae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_9 as unit_7f73d511dcbf
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3db7d6d4ae = True
    try:
        value_5 = local_t2p_l511_fda375da5f_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l513_e75f8ec5d5_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l510_f728cb540b_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l513_e75f8ec5d5_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_7f73d511dcbf.fn____npm_cache_packages_e149b34141797f1bdf_1cc304c85a(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value
