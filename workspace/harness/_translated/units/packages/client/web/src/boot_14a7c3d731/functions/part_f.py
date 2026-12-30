# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_ts_t2p_modu_45481157b1 = False
def fn_packages_client_web_src_boot_ts_t2p_modu_45481157b1(state) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_modu_45481157b1"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_modu_45481157b1, unit_4d89f1d7a209, unit_69b94ece6019, unit_73e301235121, unit_97fa23a61177, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_d92e9b45c96d, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_modu_45481157b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_3 as unit_69b94ece6019
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_2 as unit_97fa23a61177
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.web.src import boot_14a7c3d731 as unit_d92e9b45c96d
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_boot_ts_t2p_modu_45481157b1 = True
    try:
        value_1 = state.global_packages_client_web_src_boot_ts_AppWebEn_b559bfdf3b
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "AppWebEntry", False, True)
        local_t2p_l1_135d58562b_2 = value_2
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l2_2f5406a576_4 = value_4
        value_6 = local_t2p_l1_135d58562b_2
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1, argument2, argument3):
                return unit_69b94ece6019.fn_packages_client_web_src_boot_ts_t2p_cons_2f1930a956(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_69b94ece6019.fn_packages_client_web_src_boot_ts_t2p_cons_2f1930a956, invoke, clone, state._function_code(unit_69b94ece6019.fn_packages_client_web_src_boot_ts_t2p_cons_2f1930a956), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = local_t2p_l2_2f5406a576_4
        value_13 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceClassNew_85784____a248521bcf(state, "AppWebEntry", value_11, value_12, True)
        local_t2p_l3_4724bf89c3_13 = value_13
        value_15 = local_t2p_l3_4724bf89c3_13
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "prototype", True)
        local_t2p_l4_683efe3e44_16 = value_16
        value_18 = local_t2p_l4_683efe3e44_16
        value_19 = local_t2p_l1_135d58562b_2
        value_20 = _Cell(value_19)
        def value_21(capture0):
            def invoke(argument1, argument2):
                return unit_97fa23a61177.fn_packages_client_web_src_boot_ts_t2p_asyn_05832ef7cc(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _Cell(value_22)
                return value_21(value_23)
            return _Function(unit_97fa23a61177.fn_packages_client_web_src_boot_ts_t2p_asyn_05832ef7cc, invoke, clone, state._function_code(unit_97fa23a61177.fn_packages_client_web_src_boot_ts_t2p_asyn_05832ef7cc), (state, capture0,))
        value_24 = value_21(value_20)
        value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "run", 1.0, value_24, True)
        value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_18, "run", value_25, True)
        value_27 = local_t2p_l4_683efe3e44_16
        value_28 = local_t2p_l1_135d58562b_2
        value_29 = _Cell(value_28)
        def value_30(capture0):
            def invoke(argument1, argument2):
                return unit_69b94ece6019.fn_packages_client_web_src_boot_ts_t2p_asyn_af15898dca(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_31 = capture0._value if not capture0._state else capture0.get()
                value_32 = _Cell(value_31)
                return value_30(value_32)
            return _Function(unit_69b94ece6019.fn_packages_client_web_src_boot_ts_t2p_asyn_af15898dca, invoke, clone, state._function_code(unit_69b94ece6019.fn_packages_client_web_src_boot_ts_t2p_asyn_af15898dca), (state, capture0,))
        value_33 = value_30(value_29)
        value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "dispose", 0.0, value_33, True)
        value_35 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_27, "dispose", value_34, True)
        value_36 = local_t2p_l4_683efe3e44_16
        value_37 = local_t2p_l1_135d58562b_2
        value_38 = _Cell(value_37)
        def value_39(capture0):
            def invoke(argument1, argument2):
                return unit_97fa23a61177.fn_packages_client_web_src_boot_ts_t2p_asyn_b0699e6304(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_40 = capture0._value if not capture0._state else capture0.get()
                value_41 = _Cell(value_40)
                return value_39(value_41)
            return _Function(unit_97fa23a61177.fn_packages_client_web_src_boot_ts_t2p_asyn_b0699e6304, invoke, clone, state._function_code(unit_97fa23a61177.fn_packages_client_web_src_boot_ts_t2p_asyn_b0699e6304), (state, capture0,))
        value_42 = value_39(value_38)
        value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "prefetchImmediateTier", 1.0, value_42, True)
        value_44 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_36, "prefetchImmediateTier", value_43, True)
        value_45 = local_t2p_l1_135d58562b_2
        value_46 = local_t2p_l3_4724bf89c3_13
        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_45, value_46, True)
        value_48 = local_t2p_l3_4724bf89c3_13
        value_49 = value_48
        value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_49, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_217a3cf3c5 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_217a3cf3c5(state, local_t2p_l69_b7c6e616fa_0, local_t2p_l70_df915044d4_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_217a3cf3c5"
    if not _by_value:
        local_t2p_l69_b7c6e616fa_0 = local_t2p_l69_b7c6e616fa_0._value if not local_t2p_l69_b7c6e616fa_0._state else local_t2p_l69_b7c6e616fa_0.get()
        local_t2p_l70_df915044d4_1 = local_t2p_l70_df915044d4_1._value if not local_t2p_l70_df915044d4_1._state else local_t2p_l70_df915044d4_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_217a3cf3c5, unit_232313f05355, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b302c8ce0eaa, unit_d79bc5f7d0bd, unit_f1f35b87b8a3
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_217a3cf3c5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.packages.client.web.src import boot_client_bc70d6baf0 as unit_b302c8ce0eaa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_b as unit_f1f35b87b8a3
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_217a3cf3c5 = True
    try:
        value_3 = local_t2p_l70_df915044d4_1
        value_4 = state.global_packages_client_web_src_boot_client_ts_t_32a2918cad
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_4, "bootClient", "bootClient", True)
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l71_410ee583b3_7 = value_7
        value_9 = local_t2p_l71_410ee583b3_7
        value_10 = local_t2p_l70_df915044d4_1
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_10, "ctx_3980", True)
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "ctx", value_11, True)
        value_13 = local_t2p_l71_410ee583b3_7
        value_14 = local_t2p_l70_df915044d4_1
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_14, "modules_3508", True)
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "modules", value_15, True)
        value_17 = local_t2p_l71_410ee583b3_7
        value_18 = local_t2p_l70_df915044d4_1
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_18, True)
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "manifest", True)
        value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "manifest", value_20, True)
        value_22 = local_t2p_l71_410ee583b3_7
        value_23 = local_t2p_l69_b7c6e616fa_0
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l70_df915044d4_1
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_25, True)
        value_27 = _Cell(value_26)
        def value_28(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_f1f35b87b8a3.fn_packages_client_web_src_boot_ts_t2p_call_021dc8942e(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_29 = capture0._value if not capture0._state else capture0.get()
                value_30 = _Cell(value_29)
                value_31 = capture1._value if not capture1._state else capture1.get()
                value_32 = _storage._copy_e18b50ad06c684(value_31, True)
                value_33 = _Cell(value_32)
                return value_28(value_30, value_33)
            return _Function(unit_f1f35b87b8a3.fn_packages_client_web_src_boot_ts_t2p_call_021dc8942e, invoke, clone, state._function_code(unit_f1f35b87b8a3.fn_packages_client_web_src_boot_ts_t2p_call_021dc8942e), (state, capture0, capture1,))
        value_34 = value_28(value_24, value_27)
        value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "onEntryState", 2.0, "", False, True, value_34, True)
        value_36 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_22, "onEntryState", value_35, True)
        value_37 = local_t2p_l71_410ee583b3_7
        value_38 = value_37
        value_39 = _Cell(value_38)
        value_40 = _Vector([value_39], 1)
        local_t2p_l72_8a8b358134_40 = _Cell(value_40)
        value_42 = local_t2p_l72_8a8b358134_40
        value_43 = value_42
        value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_5, value_6, value_43, "bootClient", True, True)
        value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_44, True)
        value_46 = local_t2p_l70_df915044d4_1
        value_47 = local_t2p_l69_b7c6e616fa_0
        value_48 = _Cell(value_47)
        def value_49(capture0):
            def invoke(argument1):
                return unit_f1f35b87b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_1f1015c0be(state, capture0, _Cell(argument1))
            def clone():
                value_50 = capture0._value if not capture0._state else capture0.get()
                value_51 = _Cell(value_50)
                return value_49(value_51)
            return _Function(unit_f1f35b87b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_1f1015c0be, invoke, clone, state._function_code(unit_f1f35b87b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_1f1015c0be), (state, capture0,))
        value_52 = value_49(value_48)
        value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_46, value_52, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_4a4c7325b5 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_4a4c7325b5(state, local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_4a4c7325b5"
    if not _by_value:
        local_t2p_l140_e536a2cffc_0 = local_t2p_l140_e536a2cffc_0._value if not local_t2p_l140_e536a2cffc_0._state else local_t2p_l140_e536a2cffc_0.get()
        local_t2p_l141_870182163f_1 = local_t2p_l141_870182163f_1._value if not local_t2p_l141_870182163f_1._state else local_t2p_l141_870182163f_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_4a4c7325b5, unit_97fa23a61177, unit_9cf40e83cb9a, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_4a4c7325b5:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_2 as unit_97fa23a61177
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_4a4c7325b5 = True
    try:
        value_3 = local_t2p_l141_870182163f_1
        value_4 = local_t2p_l141_870182163f_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "moduleLoader_2797", True)
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_5, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_9, True)
        value_11 = local_t2p_l141_870182163f_1
        value_12 = local_t2p_l140_e536a2cffc_0
        value_13 = _Cell(value_12)
        def value_14(capture0):
            def invoke(argument1):
                return unit_97fa23a61177.fn_packages_client_web_src_boot_ts_t2p_asyn_5399efd770(state, capture0, _Cell(argument1))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _Cell(value_15)
                return value_14(value_16)
            return _Function(unit_97fa23a61177.fn_packages_client_web_src_boot_ts_t2p_asyn_5399efd770, invoke, clone, state._function_code(unit_97fa23a61177.fn_packages_client_web_src_boot_ts_t2p_asyn_5399efd770), (state, capture0,))
        value_17 = value_14(value_13)
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_17, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_27d8fbfb7a = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_27d8fbfb7a(state, local_t2p_l144_afba9a0f90_0, local_t2p_l145_0cd52f4c23_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_27d8fbfb7a"
    if not _by_value:
        local_t2p_l144_afba9a0f90_0 = local_t2p_l144_afba9a0f90_0._value if not local_t2p_l144_afba9a0f90_0._state else local_t2p_l144_afba9a0f90_0.get()
        local_t2p_l145_0cd52f4c23_1 = local_t2p_l145_0cd52f4c23_1._value if not local_t2p_l145_0cd52f4c23_1._state else local_t2p_l145_0cd52f4c23_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_27d8fbfb7a, unit_a28d0c353178, unit_a3f5c78ce292, unit_fd3dd3c1d566
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_27d8fbfb7a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_c as unit_fd3dd3c1d566
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_27d8fbfb7a = True
    try:
        value_3 = local_t2p_l145_0cd52f4c23_1
        value_4 = local_t2p_l145_0cd52f4c23_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "win_2755", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "__ModuleLoader__", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_6, True)
        value_8 = local_t2p_l145_0cd52f4c23_1
        value_9 = local_t2p_l144_afba9a0f90_0
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1):
                return unit_fd3dd3c1d566.fn_packages_client_web_src_boot_ts_t2p_asyn_0efef1d3a1(state, capture0, _Cell(argument1))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(unit_fd3dd3c1d566.fn_packages_client_web_src_boot_ts_t2p_asyn_0efef1d3a1, invoke, clone, state._function_code(unit_fd3dd3c1d566.fn_packages_client_web_src_boot_ts_t2p_asyn_0efef1d3a1), (state, capture0,))
        value_14 = value_11(value_10)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_a6841a470a = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_a6841a470a(state, local_t2p_l161_56399994a4_0, local_t2p_l162_8080691cd2_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_a6841a470a"
    if not _by_value:
        local_t2p_l161_56399994a4_0 = local_t2p_l161_56399994a4_0._value if not local_t2p_l161_56399994a4_0._state else local_t2p_l161_56399994a4_0.get()
        local_t2p_l162_8080691cd2_1 = local_t2p_l162_8080691cd2_1._value if not local_t2p_l162_8080691cd2_1._state else local_t2p_l162_8080691cd2_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_a6841a470a, unit_a28d0c353178, unit_ff604e797b52
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_a6841a470a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_7 as unit_ff604e797b52
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_a6841a470a = True
    try:
        value_3 = local_t2p_l162_8080691cd2_1
        value_4 = local_t2p_l162_8080691cd2_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "onFailure_2099", value_5, True)
        value_7 = local_t2p_l162_8080691cd2_1
        value_8 = local_t2p_l161_56399994a4_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_asyn_0b3cd43906(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_asyn_0b3cd43906, invoke, clone, state._function_code(unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_asyn_0b3cd43906), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_c5fdf87396 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_c5fdf87396(state, local_t2p_l186_9ff616a9ae_0, local_t2p_l187_a8ac76b31e_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_c5fdf87396"
    if not _by_value:
        local_t2p_l186_9ff616a9ae_0 = local_t2p_l186_9ff616a9ae_0._value if not local_t2p_l186_9ff616a9ae_0._state else local_t2p_l186_9ff616a9ae_0.get()
        local_t2p_l187_a8ac76b31e_1 = local_t2p_l187_a8ac76b31e_1._value if not local_t2p_l187_a8ac76b31e_1._state else local_t2p_l187_a8ac76b31e_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_c5fdf87396, unit_9d21cac6e44f, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_c5fdf87396:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_0 as unit_9d21cac6e44f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_c5fdf87396 = True
    try:
        value_3 = local_t2p_l187_a8ac76b31e_1
        value_4 = local_t2p_l186_9ff616a9ae_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_9d21cac6e44f.fn_packages_client_web_src_boot_ts_t2p_asyn_b92694bc75(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_9d21cac6e44f.fn_packages_client_web_src_boot_ts_t2p_asyn_b92694bc75, invoke, clone, state._function_code(unit_9d21cac6e44f.fn_packages_client_web_src_boot_ts_t2p_asyn_b92694bc75), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_4535b29df4 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_4535b29df4(state, local_t2p_l190_f685e4f0ec_0, local_t2p_l191_cb775d94fb_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_4535b29df4"
    if not _by_value:
        local_t2p_l190_f685e4f0ec_0 = local_t2p_l190_f685e4f0ec_0._value if not local_t2p_l190_f685e4f0ec_0._state else local_t2p_l190_f685e4f0ec_0.get()
        local_t2p_l191_cb775d94fb_1 = local_t2p_l191_cb775d94fb_1._value if not local_t2p_l191_cb775d94fb_1._state else local_t2p_l191_cb775d94fb_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_4535b29df4, unit_4312bb1193ed, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_4535b29df4:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_9 as unit_4312bb1193ed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_4535b29df4 = True
    try:
        value_3 = local_t2p_l191_cb775d94fb_1
        value_4 = local_t2p_l191_cb775d94fb_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "modules", True)
        local_t2p_l192_b4c235048b_6 = value_6
        value_8 = local_t2p_l192_b4c235048b_6
        value_9 = value_8.tag
        value_10 = value_9 == 0
        value_11 = value_10
        if not value_10:
            value_12 = local_t2p_l192_b4c235048b_6
            value_13 = value_12.tag
            value_14 = value_13 == 1
            value_11 = value_14
        if value_11:
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_15 = value_16
        else:
            value_17 = local_t2p_l192_b4c235048b_6
            local_t2p_l193_447a231ebb_17 = value_17
            value_19 = local_t2p_l193_447a231ebb_17
            value_20 = "dispose"
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
            value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_19, value_21, True)
            local_t2p_l194_cfeac37c04_22 = value_22
            value_24 = local_t2p_l193_447a231ebb_17
            value_25 = local_t2p_l194_cfeac37c04_22
            value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_24, value_25, True)
            local_t2p_l195_c327a541d6_26 = value_26
            value_28 = local_t2p_l195_c327a541d6_26
            value_29 = local_t2p_l193_447a231ebb_17
            value_30 = local_t2p_l194_cfeac37c04_22
            value_31 = _Vector([], 0)
            local_t2p_l196_c7afb23433_31 = _Cell(value_31)
            value_33 = local_t2p_l196_c7afb23433_31
            value_34 = value_33
            value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_28, value_29, value_30, value_34, True)
            value_36 = value_35
            value_15 = value_36
        value_37 = value_15
        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_37, True)
        value_39 = local_t2p_l191_cb775d94fb_1
        value_40 = local_t2p_l190_f685e4f0ec_0
        value_41 = _Cell(value_40)
        def value_42(capture0):
            def invoke(argument1):
                return unit_4312bb1193ed.fn_packages_client_web_src_boot_ts_t2p_asyn_2509be6aa2(state, capture0, _Cell(argument1))
            def clone():
                value_43 = capture0._value if not capture0._state else capture0.get()
                value_44 = _Cell(value_43)
                return value_42(value_44)
            return _Function(unit_4312bb1193ed.fn_packages_client_web_src_boot_ts_t2p_asyn_2509be6aa2, invoke, clone, state._function_code(unit_4312bb1193ed.fn_packages_client_web_src_boot_ts_t2p_asyn_2509be6aa2), (state, capture0,))
        value_45 = value_42(value_41)
        value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_39, value_45, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_5cd829509f = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_5cd829509f(state, local_t2p_l203_4e0e49947a_0, local_t2p_l204_5d2babe075_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_5cd829509f"
    if not _by_value:
        local_t2p_l203_4e0e49947a_0 = local_t2p_l203_4e0e49947a_0._value if not local_t2p_l203_4e0e49947a_0._state else local_t2p_l203_4e0e49947a_0.get()
        local_t2p_l204_5d2babe075_1 = local_t2p_l204_5d2babe075_1._value if not local_t2p_l204_5d2babe075_1._state else local_t2p_l204_5d2babe075_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_5cd829509f, unit_a28d0c353178, unit_f1f35b87b8a3
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_5cd829509f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_b as unit_f1f35b87b8a3
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_5cd829509f = True
    try:
        value_3 = local_t2p_l204_5d2babe075_1
        value_4 = local_t2p_l204_5d2babe075_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l203_4e0e49947a_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_f1f35b87b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_298c30374d(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_f1f35b87b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_298c30374d, invoke, clone, state._function_code(unit_f1f35b87b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_298c30374d), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_45760d391a = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_45760d391a(state, local_t2p_l246_0cb76d6b74_0, local_t2p_l247_8ba40fafca_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_45760d391a"
    if not _by_value:
        local_t2p_l247_8ba40fafca_1 = local_t2p_l247_8ba40fafca_1._value if not local_t2p_l247_8ba40fafca_1._state else local_t2p_l247_8ba40fafca_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_45760d391a, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_45760d391a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_45760d391a = True
    try:
        value_3 = local_t2p_l247_8ba40fafca_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_2114c10aae = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_2114c10aae(state, local_t2p_l308_3e54626ab3_0, local_t2p_l309_1a90556cb8_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_2114c10aae"
    if not _by_value:
        local_t2p_l308_3e54626ab3_0 = local_t2p_l308_3e54626ab3_0._value if not local_t2p_l308_3e54626ab3_0._state else local_t2p_l308_3e54626ab3_0.get()
        local_t2p_l309_1a90556cb8_1 = local_t2p_l309_1a90556cb8_1._value if not local_t2p_l309_1a90556cb8_1._state else local_t2p_l309_1a90556cb8_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_2114c10aae, unit_a28d0c353178, unit_ff604e797b52
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_2114c10aae:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_7 as unit_ff604e797b52
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_2114c10aae = True
    try:
        value_3 = local_t2p_l309_1a90556cb8_1
        value_4 = local_t2p_l309_1a90556cb8_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:5632:5659:parameterInput", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l309_1a90556cb8_1
        value_8 = local_t2p_l308_3e54626ab3_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_asyn_84c8002bc6(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_asyn_84c8002bc6, invoke, clone, state._function_code(unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_asyn_84c8002bc6), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_AppWebEn_34f25979d5 = False
def fn_packages_client_web_src_boot_ts_AppWebEn_34f25979d5(state):
    "Generated function: fn_packages_client_web_src_boot_ts_AppWebEn_34f25979d5"
    global _linked_fn_packages_client_web_src_boot_ts_AppWebEn_34f25979d5, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_boot_ts_AppWebEn_34f25979d5:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_boot_ts_AppWebEn_34f25979d5 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "AppWebEntry", True, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
