# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_ts_t2p_modu_fc9193c916 = False
def fn_packages_client_web_src_boot_ts_t2p_modu_fc9193c916(state):
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_modu_fc9193c916"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_modu_fc9193c916, unit_4fe7429eef46, unit_570d2b67ab79, unit_7f5e3bef4316, unit_8708833b1cd3, unit_9c5df2260528, unit_b302c8ce0eaa, unit_f7c13dabac4e
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_modu_fc9193c916:
        from harness._translated.units.packages.client.web.lib import base_9df3e97fe2 as unit_4fe7429eef46
        from harness._translated.units.packages.client.web.src import boot_page_ac95f76a67 as unit_570d2b67ab79
        from harness._translated.units.packages.client.web.src import seed_0bc9dab680 as unit_7f5e3bef4316
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from harness._translated.units.packages.client.web.src import mount_5baeb50588 as unit_9c5df2260528
        from harness._translated.units.packages.client.web.src import boot_client_bc70d6baf0 as unit_b302c8ce0eaa
        from harness._translated.units.packages.client.web.src.window_drag import recall_cc8d3fc9ae as unit_f7c13dabac4e
        _linked_fn_packages_client_web_src_boot_ts_t2p_modu_fc9193c916 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
                value_2 = _Cell(value_1)
                value_3 = state.global_packages_client_web_src_boot_client_ts_t_32a2918cad.get()
                value_4 = _Cell(value_3)
                value_5 = state.global_packages_client_web_src_boot_page_ts_t2p_d51c61a568.get()
                value_6 = _Cell(value_5)
                value_7 = state.global_packages_client_web_src_mount_ts_t2p_mod_f5d82ddd96.get()
                value_8 = _Cell(value_7)
                value_9 = state.global_packages_client_web_src_seed_ts_t2p_modu_cfb692a36b.get()
                value_10 = _Cell(value_9)
                value_11 = state.global_packages_client_web_src_window_drag_reca_e7ab97e7f0.get()
                value_12 = _Cell(value_11)
                value_13 = state.global_t2p_css_06d1c672735a62231efb476e8a8c1702_bc0e7953a0.get()
                value_14 = _Cell(value_13)
                value_15 = _Vector([value_2, value_4, value_6, value_8, value_10, value_12, value_14], 7)
                local_t2p_l5_b0cb50bf84_15 = _roots.bind(_Cell(value_15))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_17 = local_t2p_l5_b0cb50bf84_15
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
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("Context")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("@deepseek-ai/cordis")
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_4312bb1193ed.fn_packages_client_web_src_boot_ts_t2p_modu_cfff88e07a(state)
                    def clone():
                        return value_3()
                    return _Function(unit_4312bb1193ed.fn_packages_client_web_src_boot_ts_t2p_modu_cfff88e07a, invoke, clone, state._function_code(unit_4312bb1193ed.fn_packages_client_web_src_boot_ts_t2p_modu_cfff88e07a), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("bootClient")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("./boot-client.ts")
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke():
                        return unit_fd3dd3c1d566.fn_packages_client_web_src_boot_ts_t2p_modu_784578a68c(state)
                    def clone():
                        return value_10()
                    return _Function(unit_fd3dd3c1d566.fn_packages_client_web_src_boot_ts_t2p_modu_784578a68c, invoke, clone, state._function_code(unit_fd3dd3c1d566.fn_packages_client_web_src_boot_ts_t2p_modu_784578a68c), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_8, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("BootPage")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("./boot-page.ts")
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke():
                        return unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_modu_02f0cb9b4a(state)
                    def clone():
                        return value_17()
                    return _Function(unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_modu_02f0cb9b4a, invoke, clone, state._function_code(unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_modu_02f0cb9b4a), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_15, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("mountClient")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("./mount.ts")
                _stmt_stack[-1].append(value_23)
                def value_24():
                    def invoke():
                        return unit_9d21cac6e44f.fn_packages_client_web_src_boot_ts_t2p_modu_ff795af272(state)
                    def clone():
                        return value_24()
                    return _Function(unit_9d21cac6e44f.fn_packages_client_web_src_boot_ts_t2p_modu_ff795af272, invoke, clone, state._function_code(unit_9d21cac6e44f.fn_packages_client_web_src_boot_ts_t2p_modu_ff795af272), (state, ))
                value_25 = _roots.keep(value_24())
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_22, value_23, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("getStaticModules")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("./seed.ts")
                _stmt_stack[-1].append(value_30)
                def value_31():
                    def invoke():
                        return unit_4312bb1193ed.fn_packages_client_web_src_boot_ts_t2p_modu_6d9692109c(state)
                    def clone():
                        return value_31()
                    return _Function(unit_4312bb1193ed.fn_packages_client_web_src_boot_ts_t2p_modu_6d9692109c, invoke, clone, state._function_code(unit_4312bb1193ed.fn_packages_client_web_src_boot_ts_t2p_modu_6d9692109c), (state, ))
                value_32 = _roots.keep(value_31())
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_29, value_30, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("installWindowDragRecall")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("./window-drag/recall.ts")
                _stmt_stack[-1].append(value_37)
                def value_38():
                    def invoke():
                        return unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_modu_8d4d2a7262(state)
                    def clone():
                        return value_38()
                    return _Function(unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_modu_8d4d2a7262, invoke, clone, state._function_code(unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_modu_8d4d2a7262), (state, ))
                value_39 = _roots.keep(value_38())
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_36, value_37, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _roots.keep(_Vector([value_7, value_14, value_21, value_28, value_35, value_42], 6))
                local_t2p_l7_cf2c831fd4_43 = _roots.bind(_Cell(value_43))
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
                value_45 = local_t2p_l7_cf2c831fd4_43
                _roots.operands[0].append(value_45)
                return value_45
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f329de291d = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_f329de291d(state, local_t2p_l95_83189293b8_0, local_t2p_l96_15cb31a92e_1) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_f329de291d"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f329de291d, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_f5c43983ab44
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f329de291d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_d as unit_f5c43983ab44
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f329de291d = True
    with state._heap.frame(state, (local_t2p_l95_83189293b8_0, local_t2p_l96_15cb31a92e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l96_15cb31a92e_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l96_15cb31a92e_1.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l97_710aa6b62f_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_7)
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
                        value_9 = local_t2p_l97_710aa6b62f_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "prefetchImmediateTier"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l98_fb80d8a83a_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l98_fb80d8a83a_14)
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
                        value_16 = local_t2p_l97_710aa6b62f_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l98_fb80d8a83a_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l99_92f082e013_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l99_92f082e013_20)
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
                    value_22 = local_t2p_l99_92f082e013_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l97_710aa6b62f_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l98_fb80d8a83a_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l96_15cb31a92e_1.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("modules_3508")
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_29, value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _roots.keep(_Vector([value_32], 1))
                            local_t2p_l100_b145b592de_33 = _roots.bind(_Cell(value_33))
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
                        value_35 = _roots.keep(local_t2p_l100_b145b592de_33)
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
                value_42 = local_t2p_l96_15cb31a92e_1.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l95_83189293b8_0.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                def value_46(capture0):
                    def invoke(argument1):
                        return unit_f5c43983ab44.fn_packages_client_web_src_boot_ts_t2p_asyn_a96b13f74e(state, capture0, _Cell(argument1))
                    def clone():
                        value_47 = capture0.get()
                        value_48 = _Cell(value_47)
                        return value_46(value_48)
                    return _Function(unit_f5c43983ab44.fn_packages_client_web_src_boot_ts_t2p_asyn_a96b13f74e, invoke, clone, state._function_code(unit_f5c43983ab44.fn_packages_client_web_src_boot_ts_t2p_asyn_a96b13f74e), (state, capture0,))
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

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_534c80f074 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_534c80f074(state, local_t2p_l113_2af19f2002_0, local_t2p_l114_c1b047f1d0_1) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_534c80f074"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_534c80f074, unit_232313f05355, unit_3d0c4d3b503e, unit_5f1acd6a945c, unit_7f5e3bef4316, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_cddec741b7ca, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_534c80f074:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.web.src import seed_0bc9dab680 as unit_7f5e3bef4316
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_e as unit_cddec741b7ca
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_534c80f074 = True
    with state._heap.frame(state, (local_t2p_l113_2af19f2002_0, local_t2p_l114_c1b047f1d0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l114_c1b047f1d0_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l114_c1b047f1d0_1.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("moduleLoader_2797")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l115_7d3eede67d_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l115_7d3eede67d_8)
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
                        value_10 = local_t2p_l115_7d3eede67d_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "create"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l116_1b5eaeac14_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l116_1b5eaeac14_15)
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
                        value_17 = local_t2p_l115_7d3eede67d_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l116_1b5eaeac14_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l117_eddef7ff3e_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l117_eddef7ff3e_21)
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
                    value_23 = local_t2p_l117_eddef7ff3e_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l115_7d3eede67d_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l116_1b5eaeac14_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_29 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_29)
                                    local_t2p_l118_0f6ac37989_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l118_0f6ac37989_29)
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
                                    value_31 = local_t2p_l118_0f6ac37989_29
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell("boot")
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = local_t2p_l114_c1b047f1d0_1.get()
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell("win_2755")
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_35, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell("__DSH_BOOT__")
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_38, value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_32, value_33, value_41)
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
                                    value_43 = local_t2p_l118_0f6ac37989_29
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell("staticModules")
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = state.global_packages_client_web_src_seed_ts_t2p_modu_cfb692a36b.get()
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell("getStaticModules")
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell("getStaticModules")
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_47, value_48, value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_54 = _Vector([], 0)
                                            local_t2p_l119_ee62bc8e3f_54 = _roots.bind(_Cell(value_54))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_56 = _roots.keep(local_t2p_l119_ee62bc8e3f_54)
                                        value_57 = value_56
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell("getStaticModules")
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(True)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_51, value_53, value_58, value_59, value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_44, value_45, value_62)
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
                                    value_64 = local_t2p_l118_0f6ac37989_29
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_66 = local_t2p_l114_c1b047f1d0_1.get()
                                            _stmt_stack[-1].append(value_66)
                                            value_67 = _Cell(value_66)
                                            _stmt_stack[-1].append(value_67)
                                            value_68 = _Cell("transport_3349")
                                            _stmt_stack[-1].append(value_68)
                                            value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_67, value_68)
                                            _stmt_stack[-1].append(value_69)
                                            local_t2p_l120_83e9545801_69 = value_69
                                            _roots.scopes[-1].append(local_t2p_l120_83e9545801_69)
                                        value_71 = local_t2p_l120_83e9545801_69
                                        value_72 = value_71.tag
                                        value_73 = value_72 == 0
                                        value_74 = value_73
                                        if not value_73:
                                            value_75 = local_t2p_l120_83e9545801_69
                                            value_76 = value_75.tag
                                            value_77 = value_76 == 1
                                            value_74 = value_77
                                        if value_74:
                                            value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_79)
                                            value_78 = value_79
                                        else:
                                            value_80 = local_t2p_l120_83e9545801_69
                                            value_81 = _Cell(value_80)
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = _Cell("loadBundle")
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_81, value_82)
                                            _stmt_stack[-1].append(value_83)
                                            value_78 = value_83
                                        value_84 = _roots.keep(value_78)
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell("undefined")
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _Cell(True)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_86, value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_85, value_89)
                                    value_91 = value_90
                                    value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_91,))
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell(value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_93)
                                    if value_94:
                                        def value_96():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_97 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_97)
                                                    local_t2p_l121_e79894b9e9_97 = value_97
                                                    _roots.scopes[-1].append(local_t2p_l121_e79894b9e9_97)
                                                value_99 = local_t2p_l121_e79894b9e9_97
                                                value_100 = value_99
                                            return value_100
                                        value_101 = _roots.keep(value_96())
                                        value_95 = value_101
                                    else:
                                        def value_102():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_103 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_103)
                                                    local_t2p_l122_6062ad4e09_103 = value_103
                                                    _roots.scopes[-1].append(local_t2p_l122_6062ad4e09_103)
                                                with _roots.heap.statement_context:
                                                    value_105 = local_t2p_l122_6062ad4e09_103
                                                    value_106 = _Cell(value_105)
                                                    _stmt_stack[-1].append(value_106)
                                                    value_107 = _Cell("loadBundle")
                                                    _stmt_stack[-1].append(value_107)
                                                    value_108 = local_t2p_l114_c1b047f1d0_1.get()
                                                    _stmt_stack[-1].append(value_108)
                                                    value_109 = _Cell(value_108)
                                                    _stmt_stack[-1].append(value_109)
                                                    value_110 = _Cell("transport_3349")
                                                    _stmt_stack[-1].append(value_110)
                                                    value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_109, value_110)
                                                    _stmt_stack[-1].append(value_111)
                                                    value_112 = _Cell(value_111)
                                                    _stmt_stack[-1].append(value_112)
                                                    value_113 = _Cell("loadBundle")
                                                    _stmt_stack[-1].append(value_113)
                                                    value_114 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_112, value_113)
                                                    _stmt_stack[-1].append(value_114)
                                                    value_115 = _Cell(value_114)
                                                    _stmt_stack[-1].append(value_115)
                                                    value_116 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_106, value_107, value_115)
                                                value_117 = local_t2p_l122_6062ad4e09_103
                                                value_118 = value_117
                                            return value_118
                                        value_119 = _roots.keep(value_102())
                                        value_95 = value_119
                                    value_120 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsCopyDataProperties_3922_2284866b09(state, value_65, value_120)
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
                                    value_122 = local_t2p_l118_0f6ac37989_29
                                    value_123 = _Cell(value_122)
                                    _stmt_stack[-1].append(value_123)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_124 = local_t2p_l114_c1b047f1d0_1.get()
                                            _stmt_stack[-1].append(value_124)
                                            value_125 = _Cell(value_124)
                                            _stmt_stack[-1].append(value_125)
                                            value_126 = _Cell("transport_3349")
                                            _stmt_stack[-1].append(value_126)
                                            value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_125, value_126)
                                            _stmt_stack[-1].append(value_127)
                                            local_t2p_l123_b768544202_127 = value_127
                                            _roots.scopes[-1].append(local_t2p_l123_b768544202_127)
                                        value_129 = local_t2p_l123_b768544202_127
                                        value_130 = value_129.tag
                                        value_131 = value_130 == 0
                                        value_132 = value_131
                                        if not value_131:
                                            value_133 = local_t2p_l123_b768544202_127
                                            value_134 = value_133.tag
                                            value_135 = value_134 == 1
                                            value_132 = value_135
                                        if value_132:
                                            value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_137)
                                            value_136 = value_137
                                        else:
                                            value_138 = local_t2p_l123_b768544202_127
                                            value_139 = _Cell(value_138)
                                            _stmt_stack[-1].append(value_139)
                                            value_140 = _Cell("resolveAsset")
                                            _stmt_stack[-1].append(value_140)
                                            value_141 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_139, value_140)
                                            _stmt_stack[-1].append(value_141)
                                            value_136 = value_141
                                        value_142 = _roots.keep(value_136)
                                    value_143 = _Cell(value_142)
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = _Cell("undefined")
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = _Cell(True)
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_144, value_145)
                                    _stmt_stack[-1].append(value_146)
                                    value_147 = _Cell(value_146)
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_143, value_147)
                                    value_149 = value_148
                                    value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_149,))
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = _Cell(value_150)
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_151)
                                    if value_152:
                                        def value_154():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_155 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_155)
                                                    local_t2p_l124_90f030d837_155 = value_155
                                                    _roots.scopes[-1].append(local_t2p_l124_90f030d837_155)
                                                value_157 = local_t2p_l124_90f030d837_155
                                                value_158 = value_157
                                            return value_158
                                        value_159 = _roots.keep(value_154())
                                        value_153 = value_159
                                    else:
                                        def value_160():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_161 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_161)
                                                    local_t2p_l125_dfc203f750_161 = value_161
                                                    _roots.scopes[-1].append(local_t2p_l125_dfc203f750_161)
                                                with _roots.heap.statement_context:
                                                    value_163 = local_t2p_l125_dfc203f750_161
                                                    value_164 = _Cell(value_163)
                                                    _stmt_stack[-1].append(value_164)
                                                    value_165 = _Cell("resolveAsset")
                                                    _stmt_stack[-1].append(value_165)
                                                    value_166 = local_t2p_l114_c1b047f1d0_1.get()
                                                    _stmt_stack[-1].append(value_166)
                                                    value_167 = _Cell(value_166)
                                                    _stmt_stack[-1].append(value_167)
                                                    value_168 = _Cell("transport_3349")
                                                    _stmt_stack[-1].append(value_168)
                                                    value_169 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_167, value_168)
                                                    _stmt_stack[-1].append(value_169)
                                                    value_170 = _Cell(value_169)
                                                    _stmt_stack[-1].append(value_170)
                                                    value_171 = _Cell("resolveAsset")
                                                    _stmt_stack[-1].append(value_171)
                                                    value_172 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_170, value_171)
                                                    _stmt_stack[-1].append(value_172)
                                                    value_173 = _Cell(value_172)
                                                    _stmt_stack[-1].append(value_173)
                                                    value_174 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_164, value_165, value_173)
                                                value_175 = local_t2p_l125_dfc203f750_161
                                                value_176 = value_175
                                            return value_176
                                        value_177 = _roots.keep(value_160())
                                        value_153 = value_177
                                    value_178 = _Cell(value_153)
                                    _stmt_stack[-1].append(value_178)
                                    value_179 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsCopyDataProperties_3922_2284866b09(state, value_123, value_178)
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
                                    value_180 = local_t2p_l118_0f6ac37989_29
                                    value_181 = _Cell(value_180)
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = local_t2p_l114_c1b047f1d0_1.get()
                                    _stmt_stack[-1].append(value_182)
                                    value_183 = _Cell(value_182)
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_183)
                                    _stmt_stack[-1].append(value_184)
                                    value_185 = _Cell(value_184)
                                    _stmt_stack[-1].append(value_185)
                                    value_186 = _Cell("seams")
                                    _stmt_stack[-1].append(value_186)
                                    value_187 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_185, value_186)
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = _Cell(value_187)
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsCopyDataProperties_3922_2284866b09(state, value_181, value_188)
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
                                value_190 = local_t2p_l118_0f6ac37989_29
                                value_191 = value_190
                            value_192 = _Cell(value_191)
                            _stmt_stack[-1].append(value_192)
                            value_193 = _roots.keep(_Vector([value_192], 1))
                            local_t2p_l126_a538c967b7_193 = _roots.bind(_Cell(value_193))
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
                        value_195 = _roots.keep(local_t2p_l126_a538c967b7_193)
                        value_196 = value_195
                    value_197 = _Cell(value_196)
                    _stmt_stack[-1].append(value_197)
                    value_198 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_197)
                    _stmt_stack[-1].append(value_198)
                    value_199 = value_198
                value_200 = _Cell(value_199)
                _stmt_stack[-1].append(value_200)
                value_201 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_200)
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
                value_202 = local_t2p_l114_c1b047f1d0_1.get()
                _stmt_stack[-1].append(value_202)
                value_203 = _Cell(value_202)
                _stmt_stack[-1].append(value_203)
                value_204 = local_t2p_l113_2af19f2002_0.get()
                _stmt_stack[-1].append(value_204)
                value_205 = _Cell(value_204)
                _stmt_stack[-1].append(value_205)
                def value_206(capture0):
                    def invoke(argument1):
                        return unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_asyn_00842cab9a(state, capture0, _Cell(argument1))
                    def clone():
                        value_207 = capture0.get()
                        value_208 = _Cell(value_207)
                        return value_206(value_208)
                    return _Function(unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_asyn_00842cab9a, invoke, clone, state._function_code(unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_asyn_00842cab9a), (state, capture0,))
                value_209 = _roots.keep(value_206(value_205))
                value_210 = _Cell(value_209)
                _stmt_stack[-1].append(value_210)
                value_211 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_203, value_210)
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

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_0b3cd43906 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_0b3cd43906(state, local_t2p_l159_6525af1b89_0, local_t2p_l160_dba3228c45_1) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_0b3cd43906"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_0b3cd43906, unit_a28d0c353178, unit_cddec741b7ca
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_0b3cd43906:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_e as unit_cddec741b7ca
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_0b3cd43906 = True
    with state._heap.frame(state, (local_t2p_l159_6525af1b89_0, local_t2p_l160_dba3228c45_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l160_dba3228c45_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l159_6525af1b89_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_asyn_59fb60ba9f(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_asyn_59fb60ba9f, invoke, clone, state._function_code(unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_asyn_59fb60ba9f), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_11)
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

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_818017fbf5 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_818017fbf5(state, local_t2p_l219_02df5149c4_0, local_t2p_l220_e44eb8cb0e_1) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_818017fbf5"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_818017fbf5, unit_02b11a81b8a3, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_818017fbf5:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_5 as unit_02b11a81b8a3
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_818017fbf5 = True
    with state._heap.frame(state, (local_t2p_l219_02df5149c4_0, local_t2p_l220_e44eb8cb0e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l220_e44eb8cb0e_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l221_d6c300ab65_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l221_d6c300ab65_5)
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
                        value_7 = "ctx"
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
                        local_t2p_l222_6f0d581dde_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l222_6f0d581dde_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_10 = _Cell("undefined")
                            _stmt_stack[-1].append(value_10)
                            value_11 = _Cell(True)
                            _stmt_stack[-1].append(value_11)
                            value_12 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_10, value_11)
                            _stmt_stack[-1].append(value_12)
                            local_t2p_l223_5ab93ccfa9_12 = value_12
                            _roots.scopes[-1].append(local_t2p_l223_5ab93ccfa9_12)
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
                            value_14 = local_t2p_l221_d6c300ab65_5
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = local_t2p_l222_6f0d581dde_8
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l223_5ab93ccfa9_12
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(True)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_15, value_17, value_19, value_20)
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
                        value_22 = local_t2p_l223_5ab93ccfa9_12
                        value_23 = value_22
                    value_24 = _roots.keep(value_23)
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
                value_25 = local_t2p_l220_e44eb8cb0e_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l219_02df5149c4_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                def value_29(capture0):
                    def invoke(argument1):
                        return unit_02b11a81b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_f6072ff994(state, capture0, _Cell(argument1))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _Cell(value_30)
                        return value_29(value_31)
                    return _Function(unit_02b11a81b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_f6072ff994, invoke, clone, state._function_code(unit_02b11a81b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_f6072ff994), (state, capture0,))
                value_32 = _roots.keep(value_29(value_28))
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_33)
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

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f75d71690e = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_f75d71690e(state, local_t2p_l224_cf6aece5de_0, local_t2p_l225_a8efe57cb0_1) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_f75d71690e"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f75d71690e, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f75d71690e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f75d71690e = True
    with state._heap.frame(state, (local_t2p_l224_cf6aece5de_0, local_t2p_l225_a8efe57cb0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l225_a8efe57cb0_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("ctx_5261")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l225_a8efe57cb0_1.get()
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
                value_11 = local_t2p_l225_a8efe57cb0_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l224_cf6aece5de_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return fn_packages_client_web_src_boot_ts_t2p_asyn_818017fbf5(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(fn_packages_client_web_src_boot_ts_t2p_asyn_818017fbf5, invoke, clone, state._function_code(fn_packages_client_web_src_boot_ts_t2p_asyn_818017fbf5), (state, capture0,))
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

_linked_fn_packages_client_web_src_boot_ts_t2p_call_447b331ed1 = False
def fn_packages_client_web_src_boot_ts_t2p_call_447b331ed1(state, local_t2p_l284_dfa7d30a39_0, local_t2p_l285_2425caa580_1, local_t2p_l286_8dc26dbca8_2, local_t2p_l287_01dde00aec_3, local_t2p_l288_8122bdc4d3_4, local_t2p_l289_4cb4af9464_5):
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_call_447b331ed1"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_call_447b331ed1, unit_c5fed1039dd5, unit_de94e0138970
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_call_447b331ed1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_6 as unit_de94e0138970
        _linked_fn_packages_client_web_src_boot_ts_t2p_call_447b331ed1 = True
    with state._heap.frame(state, (local_t2p_l284_dfa7d30a39_0, local_t2p_l285_2425caa580_1, local_t2p_l286_8dc26dbca8_2, local_t2p_l287_01dde00aec_3, local_t2p_l288_8122bdc4d3_4, local_t2p_l289_4cb4af9464_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l284_dfa7d30a39_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l285_2425caa580_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l289_4cb4af9464_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l286_8dc26dbca8_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l287_01dde00aec_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l289_4cb4af9464_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_fn_5_b5e01e26ee(state, value_8, value_10, value_12, value_14, value_16, value_21)
                _stmt_stack[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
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

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_84c8002bc6 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_84c8002bc6(state, local_t2p_l306_e215249c92_0, local_t2p_l307_165bfd6498_1) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_84c8002bc6"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_84c8002bc6, unit_a28d0c353178, unit_cddec741b7ca
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_84c8002bc6:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_e as unit_cddec741b7ca
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_84c8002bc6 = True
    with state._heap.frame(state, (local_t2p_l306_e215249c92_0, local_t2p_l307_165bfd6498_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l307_165bfd6498_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("modules_5632")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l307_165bfd6498_1.get()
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
                value_11 = local_t2p_l307_165bfd6498_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l306_e215249c92_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_asyn_658bd03d1c(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_asyn_658bd03d1c, invoke, clone, state._function_code(unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_asyn_658bd03d1c), (state, capture0,))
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

_linked_fn_packages_client_web_src_boot_ts__initial_4e60e9c8ce = False
def fn_packages_client_web_src_boot_ts__initial_4e60e9c8ce(state) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts__initial_4e60e9c8ce"
    global _linked_fn_packages_client_web_src_boot_ts__initial_4e60e9c8ce, unit_6dba4ea30aa8
    if not _linked_fn_packages_client_web_src_boot_ts__initial_4e60e9c8ce:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_1 as unit_6dba4ea30aa8
        _linked_fn_packages_client_web_src_boot_ts__initial_4e60e9c8ce = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_6dba4ea30aa8.fn_packages_client_web_src_boot_ts__initial_d74fbf4d45(state)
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
