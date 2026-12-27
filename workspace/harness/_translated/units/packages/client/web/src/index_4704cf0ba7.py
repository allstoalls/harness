# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
def fn_packages_client_web_src_index_ts_t2p_mod_fd2b7e40a8(state) -> None:
    "Generated function: fn_packages_client_web_src_index_ts_t2p_mod_fd2b7e40a8"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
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
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global_packages_client_web_src_boot_ts_t2p_modu_3733135614.get()
                value_2 = _Cell(value_1)
                value_3 = state.global_packages_client_web_src_seed_ts_t2p_modu_cfb692a36b.get()
                value_4 = _Cell(value_3)
                value_5 = state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7.get()
                value_6 = _Cell(value_5)
                value_7 = state.global_packages_client_web_src_apply_injections_0e4f76a84a.get()
                value_8 = _Cell(value_7)
                value_9 = _Vector([value_2, value_4, value_6, value_8], 4)
                local_t2p_l1_135d58562b_9 = _roots.bind(_Cell(value_9))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_11 = local_t2p_l1_135d58562b_9
                _roots.operands[0].append(value_11)
                return value_11
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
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
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_packages_client_web_src_index_ts_t2p_mod_89edb2e9f0.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_2)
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
                value_4 = state.global_packages_client_web_src_index_ts_t2p_mod_89edb2e9f0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_5)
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
                value_7 = state.global_packages_client_web_src_index_ts_t2p_mod_89edb2e9f0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_8)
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

_linked_fn_packages_client_web_src_index_ts_t2p_mod_a42a957084 = False
def fn_packages_client_web_src_index_ts_t2p_mod_a42a957084(state):
    "Generated function: fn_packages_client_web_src_index_ts_t2p_mod_a42a957084"
    global _linked_fn_packages_client_web_src_index_ts_t2p_mod_a42a957084, unit_5f1acd6a945c
    if not _linked_fn_packages_client_web_src_index_ts_t2p_mod_a42a957084:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_packages_client_web_src_index_ts_t2p_mod_a42a957084 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("AppWebEntry")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("AppWebEntry")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("./boot.ts")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke():
                        return fn_packages_client_web_src_index_ts_t2p_mod_96d4f3d058(state)
                    def clone():
                        return value_4()
                    return _Function(fn_packages_client_web_src_index_ts_t2p_mod_96d4f3d058, invoke, clone, state._function_code(fn_packages_client_web_src_index_ts_t2p_mod_96d4f3d058), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_1, value_2, value_3, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("getStaticModules")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("getStaticModules")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("./seed.ts")
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_packages_client_web_src_index_ts_t2p_mod_1ec2c20dbb(state)
                    def clone():
                        return value_12()
                    return _Function(fn_packages_client_web_src_index_ts_t2p_mod_1ec2c20dbb, invoke, clone, state._function_code(fn_packages_client_web_src_index_ts_t2p_mod_1ec2c20dbb), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_9, value_10, value_11, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("PLATFORM_MODULES")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("PLATFORM_MODULES")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("./platform.ts")
                _stmt_stack[-1].append(value_19)
                def value_20():
                    def invoke():
                        return fn_packages_client_web_src_index_ts_t2p_mod_de725d6a82(state)
                    def clone():
                        return value_20()
                    return _Function(fn_packages_client_web_src_index_ts_t2p_mod_de725d6a82, invoke, clone, state._function_code(fn_packages_client_web_src_index_ts_t2p_mod_de725d6a82), (state, ))
                value_21 = _roots.keep(value_20())
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_17, value_18, value_19, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("PRELOADED_CLIENT_EXTERNALS")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("PRELOADED_CLIENT_EXTERNALS")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("./platform.ts")
                _stmt_stack[-1].append(value_27)
                def value_28():
                    def invoke():
                        return fn_packages_client_web_src_index_ts_t2p_mod_de725d6a82(state)
                    def clone():
                        return value_28()
                    return _Function(fn_packages_client_web_src_index_ts_t2p_mod_de725d6a82, invoke, clone, state._function_code(fn_packages_client_web_src_index_ts_t2p_mod_de725d6a82), (state, ))
                value_29 = _roots.keep(value_28())
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_25, value_26, value_27, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("applyIndexInjections")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("applyIndexInjections")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("./apply-injections.ts")
                _stmt_stack[-1].append(value_35)
                def value_36():
                    def invoke():
                        return fn_packages_client_web_src_index_ts_t2p_mod_f4dbae195c(state)
                    def clone():
                        return value_36()
                    return _Function(fn_packages_client_web_src_index_ts_t2p_mod_f4dbae195c, invoke, clone, state._function_code(fn_packages_client_web_src_index_ts_t2p_mod_f4dbae195c), (state, ))
                value_37 = _roots.keep(value_36())
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_33, value_34, value_35, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _roots.keep(_Vector([value_8, value_16, value_24, value_32, value_40], 5))
                local_t2p_l2_2f5406a576_41 = _roots.bind(_Cell(value_41))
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
                value_43 = local_t2p_l2_2f5406a576_41
                _roots.operands[0].append(value_43)
                return value_43
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_web_src_index_ts_t2p_mod_b2224e8de2(state):
    "Generated function: fn_packages_client_web_src_index_ts_t2p_mod_b2224e8de2"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l3_4724bf89c3_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l3_4724bf89c3_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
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
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_web_src_boot_ts_t2p_modu_3733135614.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_web_src_index_ts_t2p_mod_1ec2c20dbb = False
def fn_packages_client_web_src_index_ts_t2p_mod_1ec2c20dbb(state):
    "Generated function: fn_packages_client_web_src_index_ts_t2p_mod_1ec2c20dbb"
    global _linked_fn_packages_client_web_src_index_ts_t2p_mod_1ec2c20dbb, unit_7f5e3bef4316
    if not _linked_fn_packages_client_web_src_index_ts_t2p_mod_1ec2c20dbb:
        from harness._translated.units.packages.client.web.src import seed_0bc9dab680 as unit_7f5e3bef4316
        _linked_fn_packages_client_web_src_index_ts_t2p_mod_1ec2c20dbb = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_web_src_seed_ts_t2p_modu_cfb692a36b.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_web_src_index_ts_t2p_mod_de725d6a82 = False
def fn_packages_client_web_src_index_ts_t2p_mod_de725d6a82(state):
    "Generated function: fn_packages_client_web_src_index_ts_t2p_mod_de725d6a82"
    global _linked_fn_packages_client_web_src_index_ts_t2p_mod_de725d6a82, unit_f0d83459cae0
    if not _linked_fn_packages_client_web_src_index_ts_t2p_mod_de725d6a82:
        from harness._translated.units.packages.client.web.src import platform_0875dea7e8 as unit_f0d83459cae0
        _linked_fn_packages_client_web_src_index_ts_t2p_mod_de725d6a82 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_web_src_index_ts_t2p_mod_f4dbae195c = False
def fn_packages_client_web_src_index_ts_t2p_mod_f4dbae195c(state):
    "Generated function: fn_packages_client_web_src_index_ts_t2p_mod_f4dbae195c"
    global _linked_fn_packages_client_web_src_index_ts_t2p_mod_f4dbae195c, unit_878443450893
    if not _linked_fn_packages_client_web_src_index_ts_t2p_mod_f4dbae195c:
        from harness._translated.units.packages.client.web.src import apply_injections_b2fabefb5d as unit_878443450893
        _linked_fn_packages_client_web_src_index_ts_t2p_mod_f4dbae195c = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_web_src_apply_injections_0e4f76a84a.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_packages_client_web_src_index_ts_t2p_mod_cdc09901f0(state):
    "Generated function: fn_packages_client_web_src_index_ts_t2p_mod_cdc09901f0"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_web_src_index_ts_t2p_mod_89edb2e9f0.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_web_src_index_ts__initia_3145bb879a = False
def fn_packages_client_web_src_index_ts__initia_3145bb879a(state) -> None:
    "Generated function: fn_packages_client_web_src_index_ts__initia_3145bb879a"
    global _linked_fn_packages_client_web_src_index_ts__initia_3145bb879a, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_index_ts__initia_3145bb879a:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_index_ts__initia_3145bb879a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_packages_client_web_src_index_ts_t2p_mod_89edb2e9f0.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_packages_client_web_src_index_ts_t2p_mod_e5cc07f7f1(state)
                    def clone():
                        return value_3()
                    return _Function(fn_packages_client_web_src_index_ts_t2p_mod_e5cc07f7f1, invoke, clone, state._function_code(fn_packages_client_web_src_index_ts_t2p_mod_e5cc07f7f1), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_packages_client_web_src_index_ts_t2p_mod_fd2b7e40a8(state)
                    def clone():
                        return value_6()
                    return _Function(fn_packages_client_web_src_index_ts_t2p_mod_fd2b7e40a8, invoke, clone, state._function_code(fn_packages_client_web_src_index_ts_t2p_mod_fd2b7e40a8), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_2, value_5, value_8)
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
                value_10 = state.global_packages_client_web_src_index_ts_t2p_mod_89edb2e9f0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_packages_client_web_src_index_ts_t2p_mod_a42a957084(state)
                    def clone():
                        return value_12()
                    return _Function(fn_packages_client_web_src_index_ts_t2p_mod_a42a957084, invoke, clone, state._function_code(fn_packages_client_web_src_index_ts_t2p_mod_a42a957084), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_packages_client_web_src_index_ts_t2p_mod_b2224e8de2(state)
                    def clone():
                        return value_15()
                    return _Function(fn_packages_client_web_src_index_ts_t2p_mod_b2224e8de2, invoke, clone, state._function_code(fn_packages_client_web_src_index_ts_t2p_mod_b2224e8de2), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_11, value_14, value_17)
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
                value_19 = state.global_packages_client_web_src_index_ts_t2p_mod_89edb2e9f0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("packages/client/web/src/index.ts")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_20, value_21)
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

_linked_fn_packages_client_web_src_index_ts_t2p_mod_64218b1c29 = False
def fn_packages_client_web_src_index_ts_t2p_mod_64218b1c29(state):
    "Generated function: fn_packages_client_web_src_index_ts_t2p_mod_64218b1c29"
    global _linked_fn_packages_client_web_src_index_ts_t2p_mod_64218b1c29, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_index_ts_t2p_mod_64218b1c29:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_index_ts_t2p_mod_64218b1c29 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l0_f2d30b3280_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l0_f2d30b3280_1)
                    value_4 = value_3
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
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

def fn_packages_client_web_src_index_ts__initia_045fd7f69a(state) -> None:
    "Generated function: fn_packages_client_web_src_index_ts__initia_045fd7f69a"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_packages_client_web_src_index_ts__initia_3145bb879a(state)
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
