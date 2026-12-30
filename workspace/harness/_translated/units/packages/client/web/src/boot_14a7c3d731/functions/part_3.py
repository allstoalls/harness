# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_ts_t2p_modu_e37b865874 = False
def fn_packages_client_web_src_boot_ts_t2p_modu_e37b865874(state) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_modu_e37b865874"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_modu_e37b865874, unit_5f1acd6a945c, unit_d92e9b45c96d, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_modu_e37b865874:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.web.src import boot_14a7c3d731 as unit_d92e9b45c96d
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_boot_ts_t2p_modu_e37b865874 = True
    try:
        value_1 = state.global_packages_client_web_src_boot_ts_t2p_modu_3733135614
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_packages_client_web_src_boot_ts_t2p_modu_3733135614
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_packages_client_web_src_boot_ts_t2p_modu_3733135614
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f4bd85b40a = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_f4bd85b40a(state, local_t2p_l150_e87f8ce08f_0, local_t2p_l151_9fc4f6207a_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_f4bd85b40a"
    if not _by_value:
        local_t2p_l150_e87f8ce08f_0 = local_t2p_l150_e87f8ce08f_0._value if not local_t2p_l150_e87f8ce08f_0._state else local_t2p_l150_e87f8ce08f_0.get()
        local_t2p_l151_9fc4f6207a_1 = local_t2p_l151_9fc4f6207a_1._value if not local_t2p_l151_9fc4f6207a_1._state else local_t2p_l151_9fc4f6207a_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f4bd85b40a, unit_a28d0c353178, unit_de94e0138970
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f4bd85b40a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_6 as unit_de94e0138970
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f4bd85b40a = True
    try:
        value_3 = local_t2p_l151_9fc4f6207a_1
        value_4 = local_t2p_l151_9fc4f6207a_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l150_e87f8ce08f_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_asyn_c71af54cde(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_asyn_c71af54cde, invoke, clone, state._function_code(unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_asyn_c71af54cde), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_af15898dca = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_af15898dca(state, local_t2p_l241_ea025e53d8_0, local_t2p_l242_b6edf2537f_1, local_t2p_l243_ca8ea9adc4_2, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_af15898dca"
    if not _by_value:
        local_t2p_l241_ea025e53d8_0 = local_t2p_l241_ea025e53d8_0._value if not local_t2p_l241_ea025e53d8_0._state else local_t2p_l241_ea025e53d8_0.get()
        local_t2p_l242_b6edf2537f_1 = local_t2p_l242_b6edf2537f_1._value if not local_t2p_l242_b6edf2537f_1._state else local_t2p_l242_b6edf2537f_1.get()
        local_t2p_l243_ca8ea9adc4_2 = local_t2p_l243_ca8ea9adc4_2._value if not local_t2p_l243_ca8ea9adc4_2._state else local_t2p_l243_ca8ea9adc4_2.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_af15898dca, unit_02b11a81b8a3, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_af15898dca:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_5 as unit_02b11a81b8a3
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_af15898dca = True
    try:
        value_4 = local_t2p_l242_b6edf2537f_1
        value_5 = local_t2p_l243_ca8ea9adc4_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_4, value_5, True)
        local_t2p_l244_a1c0e986e2_6 = value_6
        value_8 = None
        try:
            try:
                value_10 = local_t2p_l244_a1c0e986e2_6
                value_11 = local_t2p_l241_ea025e53d8_0
                value_12 = _Cell(value_11)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_02b11a81b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_ad5bfca9e9(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0._value if not capture0._state else capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_02b11a81b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_ad5bfca9e9, invoke, clone, state._function_code(unit_02b11a81b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_ad5bfca9e9), (state, capture0,))
                value_16 = value_13(value_12)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_10, value_16, True)
                raise _Return(value_17)
            except _Thrown as value_9:
                if value_9.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l245_2dbae27358_17 = _Cell(value_9.value)
                    value_19 = local_t2p_l244_a1c0e986e2_6
                    value_20 = local_t2p_l245_2dbae27358_17._value if not local_t2p_l245_2dbae27358_17._state else local_t2p_l245_2dbae27358_17.get()
                    value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_19, value_20, True)
                    value_22 = local_t2p_l244_a1c0e986e2_6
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

_linked_fn_packages_client_web_src_boot_ts_t2p_ctor_3e113414e3 = False
def fn_packages_client_web_src_boot_ts_t2p_ctor_3e113414e3(state, local_t2p_l315_124c45f2b1_0, local_t2p_l316_152145f1e3_1, local_t2p_l317_421895d534_2, local_t2p_l318_9016ab678c_3, local_t2p_l319_55f9447d0a_4, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_ctor_3e113414e3"
    if not _by_value:
        local_t2p_l316_152145f1e3_1 = local_t2p_l316_152145f1e3_1._value if not local_t2p_l316_152145f1e3_1._state else local_t2p_l316_152145f1e3_1.get()
        local_t2p_l317_421895d534_2 = local_t2p_l317_421895d534_2._value if not local_t2p_l317_421895d534_2._state else local_t2p_l317_421895d534_2.get()
        local_t2p_l318_9016ab678c_3 = local_t2p_l318_9016ab678c_3._value if not local_t2p_l318_9016ab678c_3._state else local_t2p_l318_9016ab678c_3.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_ctor_3e113414e3, unit_4d89f1d7a209, unit_570d2b67ab79, unit_5f1acd6a945c, unit_73e301235121, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_ctor_3e113414e3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.packages.client.web.src import boot_page_ac95f76a67 as unit_570d2b67ab79
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_ts_t2p_ctor_3e113414e3 = True
    try:
        value_6 = local_t2p_l316_152145f1e3_1
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_6, "container", value_7, True)
        value_9 = local_t2p_l316_152145f1e3_1
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_9, "seams", value_10, True)
        value_12 = local_t2p_l316_152145f1e3_1
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_12, "page", value_13, True)
        value_15 = local_t2p_l316_152145f1e3_1
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_15, "ctx", value_16, True)
        value_18 = local_t2p_l316_152145f1e3_1
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_18, "stopDragRecall", value_19, True)
        value_21 = local_t2p_l316_152145f1e3_1
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_21, "modules", value_22, True)
        value_24 = local_t2p_l316_152145f1e3_1
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_24, "manifest", value_25, True)
        value_27 = local_t2p_l316_152145f1e3_1
        local_t2p_l320_011cf9de93_27 = value_27
        value_29 = "container"
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
        local_t2p_l321_fbd27d887b_30 = value_30
        value_32 = local_t2p_l317_421895d534_2
        local_t2p_l322_de35ee4485_32 = value_32
        value_34 = local_t2p_l320_011cf9de93_27
        value_35 = local_t2p_l321_fbd27d887b_30
        value_36 = local_t2p_l322_de35ee4485_32
        value_37 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_34, value_35, value_36, True, True)
        value_38 = local_t2p_l322_de35ee4485_32
        value_39 = value_38
        value_40 = value_39
        value_41 = local_t2p_l316_152145f1e3_1
        local_t2p_l323_ed570822ba_41 = value_41
        value_43 = "seams"
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
        local_t2p_l324_b4cf9a5979_44 = value_44
        value_46 = local_t2p_l318_9016ab678c_3
        local_t2p_l325_70cef00322_46 = value_46
        value_48 = local_t2p_l323_ed570822ba_41
        value_49 = local_t2p_l324_b4cf9a5979_44
        value_50 = local_t2p_l325_70cef00322_46
        value_51 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_48, value_49, value_50, True, True)
        value_52 = local_t2p_l325_70cef00322_46
        value_53 = value_52
        value_54 = value_53
        value_55 = local_t2p_l316_152145f1e3_1
        local_t2p_l326_c078a6d1d4_55 = value_55
        value_57 = "page"
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
        local_t2p_l327_e6eb69a503_58 = value_58
        value_60 = state.global_packages_client_web_src_boot_page_ts_t2p_d51c61a568
        value_60 = value_60._value if not value_60._state else value_60.get()
        value_61 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_60, "BootPage", "BootPage", True)
        value_62 = local_t2p_l317_421895d534_2
        value_63 = _Cell(value_62)
        value_64 = _Vector([value_63], 1)
        local_t2p_l328_670452ffce_64 = _Cell(value_64)
        value_66 = local_t2p_l328_670452ffce_64
        value_67 = value_66
        value_68 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_61, value_67, True)
        local_t2p_l329_66e44cccec_68 = value_68
        value_70 = local_t2p_l326_c078a6d1d4_55
        value_71 = local_t2p_l327_e6eb69a503_58
        value_72 = local_t2p_l329_66e44cccec_68
        value_73 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_70, value_71, value_72, True, True)
        value_74 = local_t2p_l329_66e44cccec_68
        value_75 = value_74
        value_76 = value_75
        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_77
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_cons_2f1930a956 = False
def fn_packages_client_web_src_boot_ts_t2p_cons_2f1930a956(state, local_t2p_l330_a7a556d2e6_0, local_t2p_l331_04a0b96ad3_1, local_t2p_l332_2e8e5cea2c_2, local_t2p_l333_c4a0bbdee7_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_cons_2f1930a956"
    if not _by_value:
        local_t2p_l330_a7a556d2e6_0 = local_t2p_l330_a7a556d2e6_0._value if not local_t2p_l330_a7a556d2e6_0._state else local_t2p_l330_a7a556d2e6_0.get()
        local_t2p_l331_04a0b96ad3_1 = local_t2p_l331_04a0b96ad3_1._value if not local_t2p_l331_04a0b96ad3_1._state else local_t2p_l331_04a0b96ad3_1.get()
        local_t2p_l332_2e8e5cea2c_2 = local_t2p_l332_2e8e5cea2c_2._value if not local_t2p_l332_2e8e5cea2c_2._state else local_t2p_l332_2e8e5cea2c_2.get()
        local_t2p_l333_c4a0bbdee7_3 = local_t2p_l333_c4a0bbdee7_3._value if not local_t2p_l333_c4a0bbdee7_3._state else local_t2p_l333_c4a0bbdee7_3.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_cons_2f1930a956, unit_51fda80c043a
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_cons_2f1930a956:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_web_src_boot_ts_t2p_cons_2f1930a956 = True
    try:
        value_5 = local_t2p_l330_a7a556d2e6_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l331_04a0b96ad3_1
        value_8 = local_t2p_l332_2e8e5cea2c_2
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 0.0, True)
        value_10 = local_t2p_l332_2e8e5cea2c_2
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 1.0, True)
        value_12 = local_t2p_l333_c4a0bbdee7_3
        value_13 = _Cell(value_12)
        value_14 = fn_packages_client_web_src_boot_ts_t2p_ctor_3e113414e3(state, value_6, value_7, value_9, value_11, value_13, True)
        return value_14
        return None
    except _Return as returned:
        return returned.value
