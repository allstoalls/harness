# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_ts_t2p_modu_fc9193c916 = False
def fn_packages_client_web_src_boot_ts_t2p_modu_fc9193c916(state):
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_modu_fc9193c916"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_modu_fc9193c916, unit_570d2b67ab79, unit_6c074d8669d7, unit_7f5e3bef4316, unit_8708833b1cd3, unit_9c5df2260528, unit_b302c8ce0eaa, unit_f7c13dabac4e
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_modu_fc9193c916:
        from harness._translated.units.packages.client.web.src import boot_page_ac95f76a67 as unit_570d2b67ab79
        from harness._translated.units.packages.client.web.lib import base_813401ed90 as unit_6c074d8669d7
        from harness._translated.units.packages.client.web.src import seed_0bc9dab680 as unit_7f5e3bef4316
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from harness._translated.units.packages.client.web.src import mount_5baeb50588 as unit_9c5df2260528
        from harness._translated.units.packages.client.web.src import boot_client_bc70d6baf0 as unit_b302c8ce0eaa
        from harness._translated.units.packages.client.web.src.window_drag import recall_cc8d3fc9ae as unit_f7c13dabac4e
        _linked_fn_packages_client_web_src_boot_ts_t2p_modu_fc9193c916 = True
    try:
        value_1 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global_packages_client_web_src_boot_client_ts_t_32a2918cad
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = state.global_packages_client_web_src_boot_page_ts_t2p_d51c61a568
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = _Cell(value_5)
        value_7 = state.global_packages_client_web_src_mount_ts_t2p_mod_f5d82ddd96
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = _Cell(value_7)
        value_9 = state.global_packages_client_web_src_seed_ts_t2p_modu_cfb692a36b
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = _Cell(value_9)
        value_11 = state.global_packages_client_web_src_window_drag_reca_e7ab97e7f0
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = _Cell(value_11)
        value_13 = state.global_t2p_css_a545fecbb1190187e7f1312ed7fa60bb_e81ca4d834
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_2, value_4, value_6, value_8, value_10, value_12, value_14], 7)
        local_t2p_l5_b0cb50bf84_15 = _Cell(value_15)
        value_17 = local_t2p_l5_b0cb50bf84_15
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_modu_d48593c3cc = False
def fn_packages_client_web_src_boot_ts_t2p_modu_d48593c3cc(state):
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_modu_d48593c3cc"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_modu_d48593c3cc, unit_4312bb1193ed, unit_5f1acd6a945c, unit_9d21cac6e44f, unit_de94e0138970, unit_fd3dd3c1d566
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_modu_d48593c3cc:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_9 as unit_4312bb1193ed
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_0 as unit_9d21cac6e44f
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_6 as unit_de94e0138970
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_c as unit_fd3dd3c1d566
        _linked_fn_packages_client_web_src_boot_ts_t2p_modu_d48593c3cc = True
    try:
        def value_1():
            def invoke():
                return unit_4312bb1193ed.fn_packages_client_web_src_boot_ts_t2p_modu_cfff88e07a(state)
            def clone():
                return value_1()
            return _Function(unit_4312bb1193ed.fn_packages_client_web_src_boot_ts_t2p_modu_cfff88e07a, invoke, clone, state._function_code(unit_4312bb1193ed.fn_packages_client_web_src_boot_ts_t2p_modu_cfff88e07a), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "Context", "@deepseek-ai/cordis", value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return unit_fd3dd3c1d566.fn_packages_client_web_src_boot_ts_t2p_modu_784578a68c(state)
            def clone():
                return value_5()
            return _Function(unit_fd3dd3c1d566.fn_packages_client_web_src_boot_ts_t2p_modu_784578a68c, invoke, clone, state._function_code(unit_fd3dd3c1d566.fn_packages_client_web_src_boot_ts_t2p_modu_784578a68c), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "bootClient", "./boot-client.ts", value_6, True)
        value_8 = _Cell(value_7)
        def value_9():
            def invoke():
                return unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_modu_02f0cb9b4a(state)
            def clone():
                return value_9()
            return _Function(unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_modu_02f0cb9b4a, invoke, clone, state._function_code(unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_modu_02f0cb9b4a), (state, ))
        value_10 = value_9()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "BootPage", "./boot-page.ts", value_10, True)
        value_12 = _Cell(value_11)
        def value_13():
            def invoke():
                return unit_9d21cac6e44f.fn_packages_client_web_src_boot_ts_t2p_modu_ff795af272(state)
            def clone():
                return value_13()
            return _Function(unit_9d21cac6e44f.fn_packages_client_web_src_boot_ts_t2p_modu_ff795af272, invoke, clone, state._function_code(unit_9d21cac6e44f.fn_packages_client_web_src_boot_ts_t2p_modu_ff795af272), (state, ))
        value_14 = value_13()
        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "mountClient", "./mount.ts", value_14, True)
        value_16 = _Cell(value_15)
        def value_17():
            def invoke():
                return unit_4312bb1193ed.fn_packages_client_web_src_boot_ts_t2p_modu_6d9692109c(state)
            def clone():
                return value_17()
            return _Function(unit_4312bb1193ed.fn_packages_client_web_src_boot_ts_t2p_modu_6d9692109c, invoke, clone, state._function_code(unit_4312bb1193ed.fn_packages_client_web_src_boot_ts_t2p_modu_6d9692109c), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "getStaticModules", "./seed.ts", value_18, True)
        value_20 = _Cell(value_19)
        def value_21():
            def invoke():
                return unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_modu_8d4d2a7262(state)
            def clone():
                return value_21()
            return _Function(unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_modu_8d4d2a7262, invoke, clone, state._function_code(unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_modu_8d4d2a7262), (state, ))
        value_22 = value_21()
        value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "installWindowDragRecall", "./window-drag/recall.ts", value_22, True)
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_4, value_8, value_12, value_16, value_20, value_24], 6)
        local_t2p_l7_cf2c831fd4_25 = _Cell(value_25)
        value_27 = local_t2p_l7_cf2c831fd4_25
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f329de291d = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_f329de291d(state, local_t2p_l95_83189293b8_0, local_t2p_l96_15cb31a92e_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_f329de291d"
    if not _by_value:
        local_t2p_l95_83189293b8_0 = local_t2p_l95_83189293b8_0._value if not local_t2p_l95_83189293b8_0._state else local_t2p_l95_83189293b8_0.get()
        local_t2p_l96_15cb31a92e_1 = local_t2p_l96_15cb31a92e_1._value if not local_t2p_l96_15cb31a92e_1._state else local_t2p_l96_15cb31a92e_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f329de291d, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f5c43983ab44
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f329de291d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_d as unit_f5c43983ab44
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f329de291d = True
    try:
        value_3 = local_t2p_l96_15cb31a92e_1
        value_4 = local_t2p_l96_15cb31a92e_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        local_t2p_l97_710aa6b62f_5 = value_5
        value_7 = local_t2p_l97_710aa6b62f_5
        value_8 = "prefetchImmediateTier"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l98_fb80d8a83a_10 = value_10
        value_12 = local_t2p_l97_710aa6b62f_5
        value_13 = local_t2p_l98_fb80d8a83a_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l99_92f082e013_14 = value_14
        value_16 = local_t2p_l99_92f082e013_14
        value_17 = local_t2p_l97_710aa6b62f_5
        value_18 = local_t2p_l98_fb80d8a83a_10
        value_19 = local_t2p_l96_15cb31a92e_1
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_19, "modules_3508", True)
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l100_b145b592de_22 = _Cell(value_22)
        value_24 = local_t2p_l100_b145b592de_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_25, True)
        value_27 = value_26
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_27, True)
        value_29 = local_t2p_l96_15cb31a92e_1
        value_30 = local_t2p_l95_83189293b8_0
        value_31 = _Cell(value_30)
        def value_32(capture0):
            def invoke(argument1):
                return unit_f5c43983ab44.fn_packages_client_web_src_boot_ts_t2p_asyn_a96b13f74e(state, capture0, _Cell(argument1))
            def clone():
                value_33 = capture0._value if not capture0._state else capture0.get()
                value_34 = _Cell(value_33)
                return value_32(value_34)
            return _Function(unit_f5c43983ab44.fn_packages_client_web_src_boot_ts_t2p_asyn_a96b13f74e, invoke, clone, state._function_code(unit_f5c43983ab44.fn_packages_client_web_src_boot_ts_t2p_asyn_a96b13f74e), (state, capture0,))
        value_35 = value_32(value_31)
        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_29, value_35, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_534c80f074 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_534c80f074(state, local_t2p_l113_2af19f2002_0, local_t2p_l114_c1b047f1d0_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_534c80f074"
    if not _by_value:
        local_t2p_l113_2af19f2002_0 = local_t2p_l113_2af19f2002_0._value if not local_t2p_l113_2af19f2002_0._state else local_t2p_l113_2af19f2002_0.get()
        local_t2p_l114_c1b047f1d0_1 = local_t2p_l114_c1b047f1d0_1._value if not local_t2p_l114_c1b047f1d0_1._state else local_t2p_l114_c1b047f1d0_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_534c80f074, unit_232313f05355, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_7f5e3bef4316, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_cddec741b7ca, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_534c80f074:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.packages.client.web.src import seed_0bc9dab680 as unit_7f5e3bef4316
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_e as unit_cddec741b7ca
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_534c80f074 = True
    try:
        value_3 = local_t2p_l114_c1b047f1d0_1
        value_4 = local_t2p_l114_c1b047f1d0_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "moduleLoader_2797", True)
        local_t2p_l115_7d3eede67d_5 = value_5
        value_7 = local_t2p_l115_7d3eede67d_5
        value_8 = "create"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l116_1b5eaeac14_10 = value_10
        value_12 = local_t2p_l115_7d3eede67d_5
        value_13 = local_t2p_l116_1b5eaeac14_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l117_eddef7ff3e_14 = value_14
        value_16 = local_t2p_l117_eddef7ff3e_14
        value_17 = local_t2p_l115_7d3eede67d_5
        value_18 = local_t2p_l116_1b5eaeac14_10
        value_19 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l118_0f6ac37989_19 = value_19
        value_21 = local_t2p_l118_0f6ac37989_19
        value_22 = local_t2p_l114_c1b047f1d0_1
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, "win_2755", True)
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "__DSH_BOOT__", True)
        value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "boot", value_24, True)
        value_26 = local_t2p_l118_0f6ac37989_19
        value_27 = state.global_packages_client_web_src_seed_ts_t2p_modu_cfb692a36b
        value_27 = value_27._value if not value_27._state else value_27.get()
        value_28 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_27, "getStaticModules", "getStaticModules", True)
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_30 = _Vector([], 0)
        local_t2p_l119_ee62bc8e3f_30 = _Cell(value_30)
        value_32 = local_t2p_l119_ee62bc8e3f_30
        value_33 = value_32
        value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_28, value_29, value_33, "getStaticModules", True, True)
        value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_26, "staticModules", value_34, True)
        value_36 = local_t2p_l118_0f6ac37989_19
        value_37 = local_t2p_l114_c1b047f1d0_1
        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_37, "transport_3349", True)
        local_t2p_l120_83e9545801_38 = value_38
        value_40 = local_t2p_l120_83e9545801_38
        value_41 = value_40.tag
        value_42 = value_41 == 0
        value_43 = value_42
        if not value_42:
            value_44 = local_t2p_l120_83e9545801_38
            value_45 = value_44.tag
            value_46 = value_45 == 1
            value_43 = value_46
        if value_43:
            value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_47 = value_48
        else:
            value_49 = local_t2p_l120_83e9545801_38
            value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_49, "loadBundle", True)
            value_47 = value_50
        value_51 = value_47
        value_52 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_53 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_51, value_52, True)
        value_54 = value_53
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_54,))
        value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_55, True)
        if value_56:
            value_58 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l121_e79894b9e9_58 = value_58
            value_60 = local_t2p_l121_e79894b9e9_58
            value_61 = value_60
            value_57 = value_61
        else:
            value_62 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l122_6062ad4e09_62 = value_62
            value_64 = local_t2p_l122_6062ad4e09_62
            value_65 = local_t2p_l114_c1b047f1d0_1
            value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_65, "transport_3349", True)
            value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_66, "loadBundle", True)
            value_68 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_64, "loadBundle", value_67, True)
            value_69 = local_t2p_l122_6062ad4e09_62
            value_70 = value_69
            value_57 = value_70
        value_71 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_36, value_57, True)
        value_72 = local_t2p_l118_0f6ac37989_19
        value_73 = local_t2p_l114_c1b047f1d0_1
        value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_73, "transport_3349", True)
        local_t2p_l123_b768544202_74 = value_74
        value_76 = local_t2p_l123_b768544202_74
        value_77 = value_76.tag
        value_78 = value_77 == 0
        value_79 = value_78
        if not value_78:
            value_80 = local_t2p_l123_b768544202_74
            value_81 = value_80.tag
            value_82 = value_81 == 1
            value_79 = value_82
        if value_79:
            value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_83 = value_84
        else:
            value_85 = local_t2p_l123_b768544202_74
            value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_85, "resolveAsset", True)
            value_83 = value_86
        value_87 = value_83
        value_88 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_89 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_87, value_88, True)
        value_90 = value_89
        value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_90,))
        value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_91, True)
        if value_92:
            value_94 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l124_90f030d837_94 = value_94
            value_96 = local_t2p_l124_90f030d837_94
            value_97 = value_96
            value_93 = value_97
        else:
            value_98 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l125_dfc203f750_98 = value_98
            value_100 = local_t2p_l125_dfc203f750_98
            value_101 = local_t2p_l114_c1b047f1d0_1
            value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_101, "transport_3349", True)
            value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_102, "resolveAsset", True)
            value_104 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_100, "resolveAsset", value_103, True)
            value_105 = local_t2p_l125_dfc203f750_98
            value_106 = value_105
            value_93 = value_106
        value_107 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_72, value_93, True)
        value_108 = local_t2p_l118_0f6ac37989_19
        value_109 = local_t2p_l114_c1b047f1d0_1
        value_110 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_109, True)
        value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_110, "seams", True)
        value_112 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_108, value_111, True)
        value_113 = local_t2p_l118_0f6ac37989_19
        value_114 = value_113
        value_115 = _Cell(value_114)
        value_116 = _Vector([value_115], 1)
        local_t2p_l126_a538c967b7_116 = _Cell(value_116)
        value_118 = local_t2p_l126_a538c967b7_116
        value_119 = value_118
        value_120 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_119, True)
        value_121 = value_120
        value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_121, True)
        value_123 = local_t2p_l114_c1b047f1d0_1
        value_124 = local_t2p_l113_2af19f2002_0
        value_125 = _Cell(value_124)
        def value_126(capture0):
            def invoke(argument1):
                return unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_asyn_00842cab9a(state, capture0, _Cell(argument1))
            def clone():
                value_127 = capture0._value if not capture0._state else capture0.get()
                value_128 = _Cell(value_127)
                return value_126(value_128)
            return _Function(unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_asyn_00842cab9a, invoke, clone, state._function_code(unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_asyn_00842cab9a), (state, capture0,))
        value_129 = value_126(value_125)
        value_130 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_123, value_129, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_0b3cd43906 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_0b3cd43906(state, local_t2p_l159_6525af1b89_0, local_t2p_l160_dba3228c45_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_0b3cd43906"
    if not _by_value:
        local_t2p_l159_6525af1b89_0 = local_t2p_l159_6525af1b89_0._value if not local_t2p_l159_6525af1b89_0._state else local_t2p_l159_6525af1b89_0.get()
        local_t2p_l160_dba3228c45_1 = local_t2p_l160_dba3228c45_1._value if not local_t2p_l160_dba3228c45_1._state else local_t2p_l160_dba3228c45_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_0b3cd43906, unit_a28d0c353178, unit_cddec741b7ca
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_0b3cd43906:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_e as unit_cddec741b7ca
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_0b3cd43906 = True
    try:
        value_3 = local_t2p_l160_dba3228c45_1
        value_4 = local_t2p_l159_6525af1b89_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_asyn_59fb60ba9f(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_asyn_59fb60ba9f, invoke, clone, state._function_code(unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_asyn_59fb60ba9f), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_818017fbf5 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_818017fbf5(state, local_t2p_l219_02df5149c4_0, local_t2p_l220_e44eb8cb0e_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_818017fbf5"
    if not _by_value:
        local_t2p_l219_02df5149c4_0 = local_t2p_l219_02df5149c4_0._value if not local_t2p_l219_02df5149c4_0._state else local_t2p_l219_02df5149c4_0.get()
        local_t2p_l220_e44eb8cb0e_1 = local_t2p_l220_e44eb8cb0e_1._value if not local_t2p_l220_e44eb8cb0e_1._state else local_t2p_l220_e44eb8cb0e_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_818017fbf5, unit_02b11a81b8a3, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_818017fbf5:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_5 as unit_02b11a81b8a3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_818017fbf5 = True
    try:
        value_3 = local_t2p_l220_e44eb8cb0e_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_3, True)
        local_t2p_l221_d6c300ab65_4 = value_4
        value_6 = "ctx"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        local_t2p_l222_6f0d581dde_7 = value_7
        value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        local_t2p_l223_5ab93ccfa9_9 = value_9
        value_11 = local_t2p_l221_d6c300ab65_4
        value_12 = local_t2p_l222_6f0d581dde_7
        value_13 = local_t2p_l223_5ab93ccfa9_9
        value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_11, value_12, value_13, True, True)
        value_15 = local_t2p_l223_5ab93ccfa9_9
        value_16 = value_15
        value_17 = value_16
        value_18 = local_t2p_l220_e44eb8cb0e_1
        value_19 = local_t2p_l219_02df5149c4_0
        value_20 = _Cell(value_19)
        def value_21(capture0):
            def invoke(argument1):
                return unit_02b11a81b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_f6072ff994(state, capture0, _Cell(argument1))
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _Cell(value_22)
                return value_21(value_23)
            return _Function(unit_02b11a81b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_f6072ff994, invoke, clone, state._function_code(unit_02b11a81b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_f6072ff994), (state, capture0,))
        value_24 = value_21(value_20)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_18, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f75d71690e = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_f75d71690e(state, local_t2p_l224_cf6aece5de_0, local_t2p_l225_a8efe57cb0_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_f75d71690e"
    if not _by_value:
        local_t2p_l224_cf6aece5de_0 = local_t2p_l224_cf6aece5de_0._value if not local_t2p_l224_cf6aece5de_0._state else local_t2p_l224_cf6aece5de_0.get()
        local_t2p_l225_a8efe57cb0_1 = local_t2p_l225_a8efe57cb0_1._value if not local_t2p_l225_a8efe57cb0_1._state else local_t2p_l225_a8efe57cb0_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f75d71690e, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f75d71690e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f75d71690e = True
    try:
        value_3 = local_t2p_l225_a8efe57cb0_1
        value_4 = local_t2p_l225_a8efe57cb0_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "ctx_5261", value_5, True)
        value_7 = local_t2p_l225_a8efe57cb0_1
        value_8 = local_t2p_l224_cf6aece5de_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return fn_packages_client_web_src_boot_ts_t2p_asyn_818017fbf5(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(fn_packages_client_web_src_boot_ts_t2p_asyn_818017fbf5, invoke, clone, state._function_code(fn_packages_client_web_src_boot_ts_t2p_asyn_818017fbf5), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_call_447b331ed1 = False
def fn_packages_client_web_src_boot_ts_t2p_call_447b331ed1(state, local_t2p_l284_dfa7d30a39_0, local_t2p_l285_2425caa580_1, local_t2p_l286_8dc26dbca8_2, local_t2p_l287_01dde00aec_3, local_t2p_l288_8122bdc4d3_4, local_t2p_l289_4cb4af9464_5, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_call_447b331ed1"
    if not _by_value:
        local_t2p_l284_dfa7d30a39_0 = local_t2p_l284_dfa7d30a39_0._value if not local_t2p_l284_dfa7d30a39_0._state else local_t2p_l284_dfa7d30a39_0.get()
        local_t2p_l285_2425caa580_1 = local_t2p_l285_2425caa580_1._value if not local_t2p_l285_2425caa580_1._state else local_t2p_l285_2425caa580_1.get()
        local_t2p_l286_8dc26dbca8_2 = local_t2p_l286_8dc26dbca8_2._value if not local_t2p_l286_8dc26dbca8_2._state else local_t2p_l286_8dc26dbca8_2.get()
        local_t2p_l287_01dde00aec_3 = local_t2p_l287_01dde00aec_3._value if not local_t2p_l287_01dde00aec_3._state else local_t2p_l287_01dde00aec_3.get()
        local_t2p_l289_4cb4af9464_5 = local_t2p_l289_4cb4af9464_5._value if not local_t2p_l289_4cb4af9464_5._state else local_t2p_l289_4cb4af9464_5.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_call_447b331ed1, unit_51fda80c043a, unit_de94e0138970
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_call_447b331ed1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_6 as unit_de94e0138970
        _linked_fn_packages_client_web_src_boot_ts_t2p_call_447b331ed1 = True
    try:
        value_7 = local_t2p_l284_dfa7d30a39_0
        value_8 = local_t2p_l285_2425caa580_1
        value_9 = local_t2p_l289_4cb4af9464_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l286_8dc26dbca8_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l287_01dde00aec_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l289_4cb4af9464_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_fn_5_b5e01e26ee(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_84c8002bc6 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_84c8002bc6(state, local_t2p_l306_e215249c92_0, local_t2p_l307_165bfd6498_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_84c8002bc6"
    if not _by_value:
        local_t2p_l306_e215249c92_0 = local_t2p_l306_e215249c92_0._value if not local_t2p_l306_e215249c92_0._state else local_t2p_l306_e215249c92_0.get()
        local_t2p_l307_165bfd6498_1 = local_t2p_l307_165bfd6498_1._value if not local_t2p_l307_165bfd6498_1._state else local_t2p_l307_165bfd6498_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_84c8002bc6, unit_a28d0c353178, unit_cddec741b7ca
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_84c8002bc6:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_e as unit_cddec741b7ca
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_84c8002bc6 = True
    try:
        value_3 = local_t2p_l307_165bfd6498_1
        value_4 = local_t2p_l307_165bfd6498_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "modules_5632", value_5, True)
        value_7 = local_t2p_l307_165bfd6498_1
        value_8 = local_t2p_l306_e215249c92_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_asyn_658bd03d1c(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_asyn_658bd03d1c, invoke, clone, state._function_code(unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_asyn_658bd03d1c), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts__initial_4e60e9c8ce = False
def fn_packages_client_web_src_boot_ts__initial_4e60e9c8ce(state) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts__initial_4e60e9c8ce"
    global _linked_fn_packages_client_web_src_boot_ts__initial_4e60e9c8ce, unit_6dba4ea30aa8
    if not _linked_fn_packages_client_web_src_boot_ts__initial_4e60e9c8ce:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_1 as unit_6dba4ea30aa8
        _linked_fn_packages_client_web_src_boot_ts__initial_4e60e9c8ce = True
    try:
        value_1 = unit_6dba4ea30aa8.fn_packages_client_web_src_boot_ts__initial_d74fbf4d45(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
