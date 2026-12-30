# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_aeaac54de4 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_aeaac54de4(state, local_t2p_l106_ce297db04e_0, local_t2p_l107_4e12ac27c8_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_aeaac54de4"
    if not _by_value:
        local_t2p_l106_ce297db04e_0 = local_t2p_l106_ce297db04e_0._value if not local_t2p_l106_ce297db04e_0._state else local_t2p_l106_ce297db04e_0.get()
        local_t2p_l107_4e12ac27c8_1 = local_t2p_l107_4e12ac27c8_1._value if not local_t2p_l107_4e12ac27c8_1._state else local_t2p_l107_4e12ac27c8_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_aeaac54de4, unit_4d89f1d7a209, unit_9d21cac6e44f, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_aeaac54de4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_0 as unit_9d21cac6e44f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_aeaac54de4 = True
    try:
        value_3 = local_t2p_l107_4e12ac27c8_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_3, True)
        local_t2p_l108_d9cd7b3475_4 = value_4
        value_6 = "modules"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        local_t2p_l109_9cb708f1bd_7 = value_7
        value_9 = local_t2p_l107_4e12ac27c8_1
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_9, "modules_3508", True)
        local_t2p_l110_ea352cdc7a_10 = value_10
        value_12 = local_t2p_l108_d9cd7b3475_4
        value_13 = local_t2p_l109_9cb708f1bd_7
        value_14 = local_t2p_l110_ea352cdc7a_10
        value_15 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_12, value_13, value_14, True, True)
        value_16 = local_t2p_l110_ea352cdc7a_10
        value_17 = value_16
        value_18 = value_17
        value_19 = local_t2p_l107_4e12ac27c8_1
        value_20 = local_t2p_l106_ce297db04e_0
        value_21 = _Cell(value_20)
        def value_22(capture0):
            def invoke(argument1):
                return unit_9d21cac6e44f.fn_packages_client_web_src_boot_ts_t2p_asyn_a94aedc261(state, capture0, _Cell(argument1))
            def clone():
                value_23 = capture0._value if not capture0._state else capture0.get()
                value_24 = _Cell(value_23)
                return value_22(value_24)
            return _Function(unit_9d21cac6e44f.fn_packages_client_web_src_boot_ts_t2p_asyn_a94aedc261, invoke, clone, state._function_code(unit_9d21cac6e44f.fn_packages_client_web_src_boot_ts_t2p_asyn_a94aedc261), (state, capture0,))
        value_25 = value_22(value_21)
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_25, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_6c0bb5ddbc = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_6c0bb5ddbc(state, local_t2p_l176_e12fe5541c_0, local_t2p_l177_6943ff4e80_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_6c0bb5ddbc"
    if not _by_value:
        local_t2p_l176_e12fe5541c_0 = local_t2p_l176_e12fe5541c_0._value if not local_t2p_l176_e12fe5541c_0._state else local_t2p_l176_e12fe5541c_0.get()
        local_t2p_l177_6943ff4e80_1 = local_t2p_l177_6943ff4e80_1._value if not local_t2p_l177_6943ff4e80_1._state else local_t2p_l177_6943ff4e80_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_6c0bb5ddbc, unit_a28d0c353178, unit_de94e0138970
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_6c0bb5ddbc:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_6 as unit_de94e0138970
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_6c0bb5ddbc = True
    try:
        value_3 = local_t2p_l177_6943ff4e80_1
        value_4 = local_t2p_l176_e12fe5541c_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_asyn_05141864c4(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_asyn_05141864c4, invoke, clone, state._function_code(unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_asyn_05141864c4), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_3, value_9, 1.0, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_4d4829db68 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_4d4829db68(state, local_t2p_l199_7c77063e68_0, local_t2p_l200_41909c15b8_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_4d4829db68"
    if not _by_value:
        local_t2p_l199_7c77063e68_0 = local_t2p_l199_7c77063e68_0._value if not local_t2p_l199_7c77063e68_0._state else local_t2p_l199_7c77063e68_0.get()
        local_t2p_l200_41909c15b8_1 = local_t2p_l200_41909c15b8_1._value if not local_t2p_l200_41909c15b8_1._state else local_t2p_l200_41909c15b8_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_4d4829db68, unit_97fa23a61177, unit_a28d0c353178, unit_b90ca878708d
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_4d4829db68:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_2 as unit_97fa23a61177
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_f as unit_b90ca878708d
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_4d4829db68 = True
    try:
        value_3 = local_t2p_l200_41909c15b8_1
        value_4 = local_t2p_l199_7c77063e68_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_c5fdf87396(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_c5fdf87396, invoke, clone, state._function_code(unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_c5fdf87396), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushFinally_20355_6e2fc1502b(state, value_3, value_9, True)
        value_11 = local_t2p_l200_41909c15b8_1
        value_12 = local_t2p_l199_7c77063e68_0
        value_13 = _Cell(value_12)
        def value_14(capture0):
            def invoke(argument1):
                return unit_97fa23a61177.fn_packages_client_web_src_boot_ts_t2p_asyn_ac3f59836a(state, capture0, _Cell(argument1))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _Cell(value_15)
                return value_14(value_16)
            return _Function(unit_97fa23a61177.fn_packages_client_web_src_boot_ts_t2p_asyn_ac3f59836a, invoke, clone, state._function_code(unit_97fa23a61177.fn_packages_client_web_src_boot_ts_t2p_asyn_ac3f59836a), (state, capture0,))
        value_17 = value_14(value_13)
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_17, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_5f67f4b9db = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_5f67f4b9db(state, local_t2p_l233_e0ea624ee3_0, local_t2p_l234_99f8724dff_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_5f67f4b9db"
    if not _by_value:
        local_t2p_l233_e0ea624ee3_0 = local_t2p_l233_e0ea624ee3_0._value if not local_t2p_l233_e0ea624ee3_0._state else local_t2p_l233_e0ea624ee3_0.get()
        local_t2p_l234_99f8724dff_1 = local_t2p_l234_99f8724dff_1._value if not local_t2p_l234_99f8724dff_1._state else local_t2p_l234_99f8724dff_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_5f67f4b9db, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9d21cac6e44f, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_5f67f4b9db:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_0 as unit_9d21cac6e44f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_5f67f4b9db = True
    try:
        value_3 = local_t2p_l234_99f8724dff_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_3, True)
        local_t2p_l235_26c22d455c_4 = value_4
        value_6 = local_t2p_l235_26c22d455c_4
        value_7 = "stopDragRecall"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l236_fe30b3e5b5_9 = value_9
        value_11 = local_t2p_l235_26c22d455c_4
        value_12 = local_t2p_l236_fe30b3e5b5_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l237_c486ecb3d7_13 = value_13
        value_15 = local_t2p_l237_c486ecb3d7_13
        value_16 = value_15.tag
        value_17 = value_16 == 0
        value_18 = value_17
        if not value_17:
            value_19 = local_t2p_l237_c486ecb3d7_13
            value_20 = value_19.tag
            value_21 = value_20 == 1
            value_18 = value_21
        if value_18:
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_22 = value_23
        else:
            value_24 = local_t2p_l237_c486ecb3d7_13
            value_25 = local_t2p_l235_26c22d455c_4
            value_26 = local_t2p_l236_fe30b3e5b5_9
            value_27 = _Vector([], 0)
            local_t2p_l238_82cc8a8f4f_27 = _Cell(value_27)
            value_29 = local_t2p_l238_82cc8a8f4f_27
            value_30 = value_29
            value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_24, value_25, value_26, value_30, True)
            value_22 = value_31
        value_32 = value_22
        value_33 = local_t2p_l234_99f8724dff_1
        value_34 = local_t2p_l233_e0ea624ee3_0
        value_35 = _Cell(value_34)
        def value_36(capture0):
            def invoke(argument1):
                return unit_9d21cac6e44f.fn_packages_client_web_src_boot_ts_t2p_asyn_78ee7a4afa(state, capture0, _Cell(argument1))
            def clone():
                value_37 = capture0._value if not capture0._state else capture0.get()
                value_38 = _Cell(value_37)
                return value_36(value_38)
            return _Function(unit_9d21cac6e44f.fn_packages_client_web_src_boot_ts_t2p_asyn_78ee7a4afa, invoke, clone, state._function_code(unit_9d21cac6e44f.fn_packages_client_web_src_boot_ts_t2p_asyn_78ee7a4afa), (state, capture0,))
        value_39 = value_36(value_35)
        value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_33, value_39, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_fn_5_41e20b769e = False
def fn_packages_client_web_src_boot_ts_t2p_fn_5_41e20b769e(state, local_t2p_l250_56655f14ae_0, local_t2p_l251_ee109d0e5e_1, local_t2p_l252_8ef0626be3_2, local_t2p_l253_976a7ba71d_3, local_t2p_l254_9eb1c5a67d_4, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_fn_5_41e20b769e"
    if not _by_value:
        local_t2p_l254_9eb1c5a67d_4 = local_t2p_l254_9eb1c5a67d_4._value if not local_t2p_l254_9eb1c5a67d_4._state else local_t2p_l254_9eb1c5a67d_4.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_fn_5_41e20b769e, unit_a3f5c78ce292
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_fn_5_41e20b769e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_packages_client_web_src_boot_ts_t2p_fn_5_41e20b769e = True
    try:
        value_6 = local_t2p_l254_9eb1c5a67d_4
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "immediately", True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts__initial_d74fbf4d45 = False
def fn_packages_client_web_src_boot_ts__initial_d74fbf4d45(state) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts__initial_d74fbf4d45"
    global _linked_fn_packages_client_web_src_boot_ts__initial_d74fbf4d45, unit_5f1acd6a945c, unit_b90ca878708d, unit_cddec741b7ca, unit_d8d0bbb06088, unit_d92e9b45c96d, unit_fa6768f26563, unit_ff604e797b52
    if not _linked_fn_packages_client_web_src_boot_ts__initial_d74fbf4d45:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_f as unit_b90ca878708d
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_e as unit_cddec741b7ca
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from harness._translated.units.packages.client.web.src import boot_14a7c3d731 as unit_d92e9b45c96d
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_7 as unit_ff604e797b52
        _linked_fn_packages_client_web_src_boot_ts__initial_d74fbf4d45 = True
    try:
        value_1 = state.global_packages_client_web_src_boot_ts_t2p_modu_3733135614
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_modu_fc9193c916(state)
            def clone():
                return value_2()
            return _Function(unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_modu_fc9193c916, invoke, clone, state._function_code(unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_modu_fc9193c916), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_modu_45481157b1(state)
            def clone():
                return value_4()
            return _Function(unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_modu_45481157b1, invoke, clone, state._function_code(unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_modu_45481157b1), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_packages_client_web_src_boot_ts_t2p_modu_3733135614
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_modu_5c2102435c(state)
            def clone():
                return value_8()
            return _Function(unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_modu_5c2102435c, invoke, clone, state._function_code(unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_modu_5c2102435c), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_modu_d48593c3cc(state)
            def clone():
                return value_10()
            return _Function(unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_modu_d48593c3cc, invoke, clone, state._function_code(unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_modu_d48593c3cc), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_packages_client_web_src_boot_ts_t2p_modu_3733135614
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "packages/client/web/src/boot.ts", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_modu_82e62f3b9e = False
def fn_packages_client_web_src_boot_ts_t2p_modu_82e62f3b9e(state):
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_modu_82e62f3b9e"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_modu_82e62f3b9e, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_modu_82e62f3b9e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_boot_ts_t2p_modu_82e62f3b9e = True
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value
