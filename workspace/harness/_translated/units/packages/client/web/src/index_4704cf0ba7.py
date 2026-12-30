# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
def fn_packages_client_web_src_index_ts_t2p_mod_fd2b7e40a8(state) -> None:
    "Generated function: fn_packages_client_web_src_index_ts_t2p_mod_fd2b7e40a8"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_index_ts_t2p_mod_e5cc07f7f1 = False
def fn_packages_client_web_src_index_ts_t2p_mod_e5cc07f7f1(state):
    "Generated function: fn_packages_client_web_src_index_ts_t2p_mod_e5cc07f7f1"
    global _linked_fn_packages_client_web_src_index_ts_t2p_mod_e5cc07f7f1, unit_7f5e3bef4316, unit_878443450893, unit_d92e9b45c96d, unit_f0d83459cae0
    if not _linked_fn_packages_client_web_src_index_ts_t2p_mod_e5cc07f7f1:
        from harness._translated.units.packages.client.web.src import seed_0bc9dab680 as unit_7f5e3bef4316
        from harness._translated.units.packages.client.web.src import apply_injections_b2fabefb5d as unit_878443450893
        from harness._translated.units.packages.client.web.src import boot_14a7c3d731 as unit_d92e9b45c96d
        from harness._translated.units.packages.client.web.src import platform_0875dea7e8 as unit_f0d83459cae0
        _linked_fn_packages_client_web_src_index_ts_t2p_mod_e5cc07f7f1 = True
    try:
        value_1 = state.global_packages_client_web_src_boot_ts_t2p_modu_3733135614
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global_packages_client_web_src_seed_ts_t2p_modu_cfb692a36b
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = _Cell(value_5)
        value_7 = state.global_packages_client_web_src_apply_injections_0e4f76a84a
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_2, value_4, value_6, value_8], 4)
        local_t2p_l1_135d58562b_9 = _Cell(value_9)
        value_11 = local_t2p_l1_135d58562b_9
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_index_ts_t2p_mod_5f5287b13c = False
def fn_packages_client_web_src_index_ts_t2p_mod_5f5287b13c(state) -> None:
    "Generated function: fn_packages_client_web_src_index_ts_t2p_mod_5f5287b13c"
    global _linked_fn_packages_client_web_src_index_ts_t2p_mod_5f5287b13c, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_index_ts_t2p_mod_5f5287b13c:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_index_ts_t2p_mod_5f5287b13c = True
    try:
        value_1 = state.global_packages_client_web_src_index_ts_t2p_mod_89edb2e9f0
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_packages_client_web_src_index_ts_t2p_mod_89edb2e9f0
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_packages_client_web_src_index_ts_t2p_mod_89edb2e9f0
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_index_ts_t2p_mod_a42a957084 = False
def fn_packages_client_web_src_index_ts_t2p_mod_a42a957084(state):
    "Generated function: fn_packages_client_web_src_index_ts_t2p_mod_a42a957084"
    global _linked_fn_packages_client_web_src_index_ts_t2p_mod_a42a957084, unit_5f1acd6a945c
    if not _linked_fn_packages_client_web_src_index_ts_t2p_mod_a42a957084:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_packages_client_web_src_index_ts_t2p_mod_a42a957084 = True
    try:
        def value_1():
            def invoke():
                return fn_packages_client_web_src_index_ts_t2p_mod_96d4f3d058(state)
            def clone():
                return value_1()
            return _Function(fn_packages_client_web_src_index_ts_t2p_mod_96d4f3d058, invoke, clone, state._function_code(fn_packages_client_web_src_index_ts_t2p_mod_96d4f3d058), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "AppWebEntry", "AppWebEntry", "./boot.ts", value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return fn_packages_client_web_src_index_ts_t2p_mod_1ec2c20dbb(state)
            def clone():
                return value_5()
            return _Function(fn_packages_client_web_src_index_ts_t2p_mod_1ec2c20dbb, invoke, clone, state._function_code(fn_packages_client_web_src_index_ts_t2p_mod_1ec2c20dbb), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "getStaticModules", "getStaticModules", "./seed.ts", value_6, True)
        value_8 = _Cell(value_7)
        def value_9():
            def invoke():
                return fn_packages_client_web_src_index_ts_t2p_mod_de725d6a82(state)
            def clone():
                return value_9()
            return _Function(fn_packages_client_web_src_index_ts_t2p_mod_de725d6a82, invoke, clone, state._function_code(fn_packages_client_web_src_index_ts_t2p_mod_de725d6a82), (state, ))
        value_10 = value_9()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "PLATFORM_MODULES", "PLATFORM_MODULES", "./platform.ts", value_10, True)
        value_12 = _Cell(value_11)
        def value_13():
            def invoke():
                return fn_packages_client_web_src_index_ts_t2p_mod_de725d6a82(state)
            def clone():
                return value_13()
            return _Function(fn_packages_client_web_src_index_ts_t2p_mod_de725d6a82, invoke, clone, state._function_code(fn_packages_client_web_src_index_ts_t2p_mod_de725d6a82), (state, ))
        value_14 = value_13()
        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "PRELOADED_CLIENT_EXTERNALS", "PRELOADED_CLIENT_EXTERNALS", "./platform.ts", value_14, True)
        value_16 = _Cell(value_15)
        def value_17():
            def invoke():
                return fn_packages_client_web_src_index_ts_t2p_mod_f4dbae195c(state)
            def clone():
                return value_17()
            return _Function(fn_packages_client_web_src_index_ts_t2p_mod_f4dbae195c, invoke, clone, state._function_code(fn_packages_client_web_src_index_ts_t2p_mod_f4dbae195c), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "applyIndexInjections", "applyIndexInjections", "./apply-injections.ts", value_18, True)
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_4, value_8, value_12, value_16, value_20], 5)
        local_t2p_l2_2f5406a576_21 = _Cell(value_21)
        value_23 = local_t2p_l2_2f5406a576_21
        return value_23
        return None
    except _Return as returned:
        return returned.value

def fn_packages_client_web_src_index_ts_t2p_mod_b2224e8de2(state):
    "Generated function: fn_packages_client_web_src_index_ts_t2p_mod_b2224e8de2"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l3_4724bf89c3_1 = _Cell(value_1)
        value_3 = local_t2p_l3_4724bf89c3_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_index_ts_t2p_mod_96d4f3d058 = False
def fn_packages_client_web_src_index_ts_t2p_mod_96d4f3d058(state):
    "Generated function: fn_packages_client_web_src_index_ts_t2p_mod_96d4f3d058"
    global _linked_fn_packages_client_web_src_index_ts_t2p_mod_96d4f3d058, unit_d92e9b45c96d
    if not _linked_fn_packages_client_web_src_index_ts_t2p_mod_96d4f3d058:
        from harness._translated.units.packages.client.web.src import boot_14a7c3d731 as unit_d92e9b45c96d
        _linked_fn_packages_client_web_src_index_ts_t2p_mod_96d4f3d058 = True
    _leaf_result = None
    value_1 = state.global_packages_client_web_src_boot_ts_t2p_modu_3733135614
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_packages_client_web_src_index_ts_t2p_mod_1ec2c20dbb = False
def fn_packages_client_web_src_index_ts_t2p_mod_1ec2c20dbb(state):
    "Generated function: fn_packages_client_web_src_index_ts_t2p_mod_1ec2c20dbb"
    global _linked_fn_packages_client_web_src_index_ts_t2p_mod_1ec2c20dbb, unit_7f5e3bef4316
    if not _linked_fn_packages_client_web_src_index_ts_t2p_mod_1ec2c20dbb:
        from harness._translated.units.packages.client.web.src import seed_0bc9dab680 as unit_7f5e3bef4316
        _linked_fn_packages_client_web_src_index_ts_t2p_mod_1ec2c20dbb = True
    _leaf_result = None
    value_1 = state.global_packages_client_web_src_seed_ts_t2p_modu_cfb692a36b
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_packages_client_web_src_index_ts_t2p_mod_de725d6a82 = False
def fn_packages_client_web_src_index_ts_t2p_mod_de725d6a82(state):
    "Generated function: fn_packages_client_web_src_index_ts_t2p_mod_de725d6a82"
    global _linked_fn_packages_client_web_src_index_ts_t2p_mod_de725d6a82, unit_f0d83459cae0
    if not _linked_fn_packages_client_web_src_index_ts_t2p_mod_de725d6a82:
        from harness._translated.units.packages.client.web.src import platform_0875dea7e8 as unit_f0d83459cae0
        _linked_fn_packages_client_web_src_index_ts_t2p_mod_de725d6a82 = True
    _leaf_result = None
    value_1 = state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_packages_client_web_src_index_ts_t2p_mod_f4dbae195c = False
def fn_packages_client_web_src_index_ts_t2p_mod_f4dbae195c(state):
    "Generated function: fn_packages_client_web_src_index_ts_t2p_mod_f4dbae195c"
    global _linked_fn_packages_client_web_src_index_ts_t2p_mod_f4dbae195c, unit_878443450893
    if not _linked_fn_packages_client_web_src_index_ts_t2p_mod_f4dbae195c:
        from harness._translated.units.packages.client.web.src import apply_injections_b2fabefb5d as unit_878443450893
        _linked_fn_packages_client_web_src_index_ts_t2p_mod_f4dbae195c = True
    _leaf_result = None
    value_1 = state.global_packages_client_web_src_apply_injections_0e4f76a84a
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn_packages_client_web_src_index_ts_t2p_mod_cdc09901f0(state):
    "Generated function: fn_packages_client_web_src_index_ts_t2p_mod_cdc09901f0"
    _leaf_result = None
    value_1 = state.global_packages_client_web_src_index_ts_t2p_mod_89edb2e9f0
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_packages_client_web_src_index_ts__initia_3145bb879a = False
def fn_packages_client_web_src_index_ts__initia_3145bb879a(state) -> None:
    "Generated function: fn_packages_client_web_src_index_ts__initia_3145bb879a"
    global _linked_fn_packages_client_web_src_index_ts__initia_3145bb879a, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_index_ts__initia_3145bb879a:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_index_ts__initia_3145bb879a = True
    try:
        value_1 = state.global_packages_client_web_src_index_ts_t2p_mod_89edb2e9f0
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_packages_client_web_src_index_ts_t2p_mod_e5cc07f7f1(state)
            def clone():
                return value_2()
            return _Function(fn_packages_client_web_src_index_ts_t2p_mod_e5cc07f7f1, invoke, clone, state._function_code(fn_packages_client_web_src_index_ts_t2p_mod_e5cc07f7f1), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn_packages_client_web_src_index_ts_t2p_mod_fd2b7e40a8(state)
            def clone():
                return value_4()
            return _Function(fn_packages_client_web_src_index_ts_t2p_mod_fd2b7e40a8, invoke, clone, state._function_code(fn_packages_client_web_src_index_ts_t2p_mod_fd2b7e40a8), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_packages_client_web_src_index_ts_t2p_mod_89edb2e9f0
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn_packages_client_web_src_index_ts_t2p_mod_a42a957084(state)
            def clone():
                return value_8()
            return _Function(fn_packages_client_web_src_index_ts_t2p_mod_a42a957084, invoke, clone, state._function_code(fn_packages_client_web_src_index_ts_t2p_mod_a42a957084), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn_packages_client_web_src_index_ts_t2p_mod_b2224e8de2(state)
            def clone():
                return value_10()
            return _Function(fn_packages_client_web_src_index_ts_t2p_mod_b2224e8de2, invoke, clone, state._function_code(fn_packages_client_web_src_index_ts_t2p_mod_b2224e8de2), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_packages_client_web_src_index_ts_t2p_mod_89edb2e9f0
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "packages/client/web/src/index.ts", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_index_ts_t2p_mod_64218b1c29 = False
def fn_packages_client_web_src_index_ts_t2p_mod_64218b1c29(state):
    "Generated function: fn_packages_client_web_src_index_ts_t2p_mod_64218b1c29"
    global _linked_fn_packages_client_web_src_index_ts_t2p_mod_64218b1c29, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_index_ts_t2p_mod_64218b1c29:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_index_ts_t2p_mod_64218b1c29 = True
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

def fn_packages_client_web_src_index_ts__initia_045fd7f69a(state) -> None:
    "Generated function: fn_packages_client_web_src_index_ts__initia_045fd7f69a"
    try:
        value_1 = fn_packages_client_web_src_index_ts__initia_3145bb879a(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
