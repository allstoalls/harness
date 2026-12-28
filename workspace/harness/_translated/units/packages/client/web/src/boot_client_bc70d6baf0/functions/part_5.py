# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_client_ts_t_a1ce3f27f4 = False
def fn_packages_client_web_src_boot_client_ts_t_a1ce3f27f4(state, local_t2p_l35_b2aa569bbd_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_a1ce3f27f4"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_a1ce3f27f4, unit_a28d0c353178, unit_cfff9b7372dd, unit_e1a6172a35cc, unit_eb829ee37b31
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_a1ce3f27f4:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_f as unit_cfff9b7372dd
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_7 as unit_e1a6172a35cc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_packages_client_web_src_boot_client_ts_t_a1ce3f27f4 = True
    with state._heap.frame(state, (local_t2p_l35_b2aa569bbd_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l35_b2aa569bbd_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTruthy_133311____8408490ece(state, value_5)
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l35_b2aa569bbd_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        def value_9():
                            def invoke(argument0):
                                return unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_ebfe120a6b(state, _Cell(argument0))
                            def clone():
                                return value_9()
                            return _Function(unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_ebfe120a6b, invoke, clone, state._function_code(unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_ebfe120a6b), (state, ))
                        value_10 = _roots.keep(value_9())
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_11)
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
                else:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l35_b2aa569bbd_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        def value_15():
                            def invoke(argument0):
                                return unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_2d75a688ea(state, _Cell(argument0))
                            def clone():
                                return value_15()
                            return _Function(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_2d75a688ea, invoke, clone, state._function_code(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_2d75a688ea), (state, ))
                        value_16 = _roots.keep(value_15())
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_17)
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

_linked_fn_packages_client_web_src_boot_client_ts_t_2ee9d56f66 = False
def fn_packages_client_web_src_boot_client_ts_t_2ee9d56f66(state, local_t2p_l96_15cb31a92e_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_2ee9d56f66"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_2ee9d56f66, unit_38893bb4b46f, unit_3d0c4d3b503e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_2ee9d56f66:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_c as unit_38893bb4b46f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_web_src_boot_client_ts_t_2ee9d56f66 = True
    with state._heap.frame(state, (local_t2p_l96_15cb31a92e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l96_15cb31a92e_0.get()
                        _stmt_stack[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell("loader_2984")
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l97_710aa6b62f_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_5)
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
                        value_7 = "internal"
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
                        local_t2p_l98_fb80d8a83a_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l98_fb80d8a83a_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_10 = local_t2p_l96_15cb31a92e_0.get()
                            _stmt_stack[-1].append(value_10)
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell("options_2854")
                            _stmt_stack[-1].append(value_12)
                            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_11, value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell("modules")
                            _stmt_stack[-1].append(value_15)
                            value_16 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_14, value_15)
                            _stmt_stack[-1].append(value_16)
                            local_t2p_l99_92f082e013_16 = value_16
                            _roots.scopes[-1].append(local_t2p_l99_92f082e013_16)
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
                            value_18 = local_t2p_l97_710aa6b62f_5
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l98_fb80d8a83a_8
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l99_92f082e013_16
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(True)
                            _stmt_stack[-1].append(value_24)
                            value_25 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSetKeyMode_348988____b184915bef(state, value_19, value_21, value_23, value_24)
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
                        value_26 = local_t2p_l99_92f082e013_16
                        value_27 = value_26
                    value_28 = _roots.keep(value_27)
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
                value_29 = local_t2p_l96_15cb31a92e_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                def value_31():
                    def invoke(argument0):
                        return unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_c615ce8c02(state, _Cell(argument0))
                    def clone():
                        return value_31()
                    return _Function(unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_c615ce8c02, invoke, clone, state._function_code(unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_c615ce8c02), (state, ))
                value_32 = _roots.keep(value_31())
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_33)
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

_linked_fn_packages_client_web_src_boot_client_ts_t_b5b0ba66ae = False
def fn_packages_client_web_src_boot_client_ts_t_b5b0ba66ae(state, local_t2p_l112_d2555c70f0_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_b5b0ba66ae"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_b5b0ba66ae, unit_38893bb4b46f, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_b5b0ba66ae:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_c as unit_38893bb4b46f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_b5b0ba66ae = True
    with state._heap.frame(state, (local_t2p_l112_d2555c70f0_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l112_d2555c70f0_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("manifest_2914")
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l112_d2555c70f0_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, value_4, value_8)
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
                value_10 = local_t2p_l112_d2555c70f0_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_a3b9807439(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_a3b9807439, invoke, clone, state._function_code(unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_a3b9807439), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_14)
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

_linked_fn_packages_client_web_src_boot_client_ts_t_13305aeb61 = False
def fn_packages_client_web_src_boot_client_ts_t_13305aeb61(state, local_t2p_l117_eddef7ff3e_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_13305aeb61"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_13305aeb61, unit_8bbb157562b1, unit_a28d0c353178, unit_f14490d39ac4, unit_f3e69b8f1871
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_13305aeb61:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_8 as unit_f14490d39ac4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_packages_client_web_src_boot_client_ts_t_13305aeb61 = True
    with state._heap.frame(state, (local_t2p_l117_eddef7ff3e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l117_eddef7ff3e_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsToOwnKey_125365____15744acabd(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l118_0f6ac37989_6 = value_6
                _roots.scopes[-1].append(local_t2p_l118_0f6ac37989_6)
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
                value_8 = local_t2p_l117_eddef7ff3e_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("@t2:async:2907:2938:excludedKeys")
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l118_0f6ac37989_6
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncArgument_8269____5a30abf791(state, value_9, value_10, value_12)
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
                value_14 = local_t2p_l117_eddef7ff3e_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l117_eddef7ff3e_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("@t2:async:2907:2938:objectPattern")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l118_0f6ac37989_6
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39212____b105066dca(state, value_20, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_15, value_24)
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
                value_26 = local_t2p_l117_eddef7ff3e_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                def value_28():
                    def invoke(argument0):
                        return unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_a118381b7a(state, _Cell(argument0))
                    def clone():
                        return value_28()
                    return _Function(unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_a118381b7a, invoke, clone, state._function_code(unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_a118381b7a), (state, ))
                value_29 = _roots.keep(value_28())
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_27, value_30)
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

_linked_fn_packages_client_web_src_boot_client_ts_t_bfd0baeb96 = False
def fn_packages_client_web_src_boot_client_ts_t_bfd0baeb96(state, local_t2p_l187_a8ac76b31e_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_bfd0baeb96"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_bfd0baeb96, unit_38893bb4b46f, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_bfd0baeb96:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_c as unit_38893bb4b46f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_bfd0baeb96 = True
    with state._heap.frame(state, (local_t2p_l187_a8ac76b31e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l187_a8ac76b31e_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("required_6023")
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l187_a8ac76b31e_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, value_4, value_8)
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
                value_10 = local_t2p_l187_a8ac76b31e_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_4ccfdae9b0(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_4ccfdae9b0, invoke, clone, state._function_code(unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_4ccfdae9b0), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_14)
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

_linked_fn_packages_client_web_src_boot_client_ts_t_3aca7f4e46 = False
def fn_packages_client_web_src_boot_client_ts_t_3aca7f4e46(state, local_t2p_l223_5ab93ccfa9_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_3aca7f4e46"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_3aca7f4e46, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a28d0c353178, unit_ac73ed8aef22, unit_cab6e4404491, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_3aca7f4e46:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_6 as unit_cab6e4404491
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_packages_client_web_src_boot_client_ts_t_3aca7f4e46 = True
    with state._heap.frame(state, (local_t2p_l223_5ab93ccfa9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l223_5ab93ccfa9_0.get()
                        _stmt_stack[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell("failures_4907")
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l224_cf6aece5de_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l224_cf6aece5de_5)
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
                        value_7 = local_t2p_l224_cf6aece5de_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = "push"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_5d48b18567(state, value_8, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l225_a8efe57cb0_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l225_a8efe57cb0_12)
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
                        value_14 = local_t2p_l224_cf6aece5de_5
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l225_a8efe57cb0_12
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39212____b105066dca(state, value_15, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l226_6c9e9c148d_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l226_6c9e9c148d_18)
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
                    value_20 = local_t2p_l226_6c9e9c148d_18
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = local_t2p_l224_cf6aece5de_5
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l225_a8efe57cb0_12
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_26 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_26)
                                    local_t2p_l227_2d4d13c241_26 = value_26
                                    _roots.scopes[-1].append(local_t2p_l227_2d4d13c241_26)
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
                                    value_28 = local_t2p_l227_2d4d13c241_26
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell("name")
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = local_t2p_l223_5ab93ccfa9_0.get()
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell("name_5013")
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_32, value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefine_35756____d72432e0ef(state, value_29, value_30, value_35)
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
                                with _roots.heap.statement_context:
                                    value_37 = local_t2p_l227_2d4d13c241_26
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell("reason")
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = "pending (waiting for service"
                                    value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = local_t2p_l223_5ab93ccfa9_0.get()
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell("missing_5482")
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_44, value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell("length")
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_47, value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = 1.0
                                    value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_51,))
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsStrictEqual_116549____e66134da2f(state, value_50, value_53)
                                    value_55 = value_54
                                    value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_55,))
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTruthy_133311____8408490ece(state, value_57)
                                    if value_58:
                                        value_60 = ""
                                        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
                                        _stmt_stack[-1].append(value_61)
                                        value_59 = value_61
                                    else:
                                        value_62 = "s"
                                        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
                                        _stmt_stack[-1].append(value_63)
                                        value_59 = value_63
                                    value_64 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = unit_de618a50001c.fn_t2p_rt_core_ts_jsTemplateText_160248____1a5fb07779(state, value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAdd_363335____7a36e3e1ec(state, value_42, value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = ": "
                                    value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_72():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_73 = local_t2p_l223_5ab93ccfa9_0.get()
                                                        _stmt_stack[-1].append(value_73)
                                                        value_74 = _Cell(value_73)
                                                        _stmt_stack[-1].append(value_74)
                                                        value_75 = _Cell("missing_5482")
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_74, value_75)
                                                        _stmt_stack[-1].append(value_76)
                                                        local_t2p_l228_6a7fb1bc94_76 = value_76
                                                        _roots.scopes[-1].append(local_t2p_l228_6a7fb1bc94_76)
                                                    with _roots.heap.statement_context:
                                                        value_78 = local_t2p_l228_6a7fb1bc94_76
                                                        value_79 = _Cell(value_78)
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = "join"
                                                        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_80,))
                                                        _stmt_stack[-1].append(value_81)
                                                        value_82 = _Cell(value_81)
                                                        _stmt_stack[-1].append(value_82)
                                                        value_83 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_5d48b18567(state, value_79, value_82)
                                                        _stmt_stack[-1].append(value_83)
                                                        local_t2p_l229_5aaa784563_83 = value_83
                                                        _roots.scopes[-1].append(local_t2p_l229_5aaa784563_83)
                                                    with _roots.heap.statement_context:
                                                        value_85 = local_t2p_l228_6a7fb1bc94_76
                                                        value_86 = _Cell(value_85)
                                                        _stmt_stack[-1].append(value_86)
                                                        value_87 = local_t2p_l229_5aaa784563_83
                                                        value_88 = _Cell(value_87)
                                                        _stmt_stack[-1].append(value_88)
                                                        value_89 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39212____b105066dca(state, value_86, value_88)
                                                        _stmt_stack[-1].append(value_89)
                                                        local_t2p_l230_8e22a7c75d_89 = value_89
                                                        _roots.scopes[-1].append(local_t2p_l230_8e22a7c75d_89)
                                                    value_91 = local_t2p_l230_8e22a7c75d_89
                                                    value_92 = _Cell(value_91)
                                                    _stmt_stack[-1].append(value_92)
                                                    value_93 = local_t2p_l228_6a7fb1bc94_76
                                                    value_94 = _Cell(value_93)
                                                    _stmt_stack[-1].append(value_94)
                                                    value_95 = local_t2p_l229_5aaa784563_83
                                                    value_96 = _Cell(value_95)
                                                    _stmt_stack[-1].append(value_96)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_97 = ", "
                                                            value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_97,))
                                                            value_99 = _Cell(value_98)
                                                            value_100 = _Vector([value_99], 1)
                                                            local_t2p_l231_a364d5672e_100 = _roots.bind(_Cell(value_100))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_102 = _roots.keep(local_t2p_l231_a364d5672e_100)
                                                        value_103 = value_102
                                                    value_104 = _Cell(value_103)
                                                    _stmt_stack[-1].append(value_104)
                                                    value_105 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_39e3bd0e37(state, value_92, value_94, value_96, value_104)
                                                    _stmt_stack[-1].append(value_105)
                                                    value_106 = value_105
                                                return value_106
                                            value_107 = _roots.keep(value_72())
                                            local_t2p_l232_30d45adcf1_107 = value_107
                                            _roots.scopes[-1].append(local_t2p_l232_30d45adcf1_107)
                                        value_109 = local_t2p_l232_30d45adcf1_107
                                        value_110 = _Cell(value_109)
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTruthy_133311____8408490ece(state, value_110)
                                        if value_111:
                                            value_113 = local_t2p_l232_30d45adcf1_107
                                            value_112 = value_113
                                        else:
                                            value_114 = "unknown"
                                            value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_114,))
                                            _stmt_stack[-1].append(value_115)
                                            value_112 = value_115
                                        value_116 = _roots.keep(value_112)
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = unit_de618a50001c.fn_t2p_rt_core_ts_jsTemplateText_160248____1a5fb07779(state, value_117)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = _Cell(value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = ")"
                                    value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _Cell(value_121)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAdd_363335____7a36e3e1ec(state, value_119, value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAdd_363335____7a36e3e1ec(state, value_71, value_124)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAdd_363335____7a36e3e1ec(state, value_68, value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefine_35756____d72432e0ef(state, value_38, value_39, value_128)
                                value_130 = local_t2p_l227_2d4d13c241_26
                                value_131 = value_130
                            value_132 = _Cell(value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = _roots.keep(_Vector([value_132], 1))
                            local_t2p_l233_e0ea624ee3_133 = _roots.bind(_Cell(value_133))
                        value_135 = _roots.keep(local_t2p_l233_e0ea624ee3_133)
                        value_136 = value_135
                    value_137 = _Cell(value_136)
                    _stmt_stack[-1].append(value_137)
                    value_138 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_39e3bd0e37(state, value_21, value_23, value_25, value_137)
                    _stmt_stack[-1].append(value_138)
                    value_139 = value_138
            _stmt_stack.append([])
            try:
                value_140 = local_t2p_l223_5ab93ccfa9_0.get()
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                def value_142():
                    def invoke(argument0):
                        return unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_74c1bf42f2(state, _Cell(argument0))
                    def clone():
                        return value_142()
                    return _Function(unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_74c1bf42f2, invoke, clone, state._function_code(unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_74c1bf42f2), (state, ))
                value_143 = _roots.keep(value_142())
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_141, value_144)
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

_linked_fn_packages_client_web_src_boot_client_ts_t_1530098d29 = False
def fn_packages_client_web_src_boot_client_ts_t_1530098d29(state, local_t2p_l277_0aa4415d08_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_1530098d29"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_1530098d29, unit_a28d0c353178, unit_ea5f73aae547
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_1530098d29:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_3 as unit_ea5f73aae547
        _linked_fn_packages_client_web_src_boot_client_ts_t_1530098d29 = True
    with state._heap.frame(state, (local_t2p_l277_0aa4415d08_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l277_0aa4415d08_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("@t2:async:5758:5766:head")
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l277_0aa4415d08_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("failures_4907")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_3, value_4, value_9)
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
                value_11 = local_t2p_l277_0aa4415d08_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13():
                    def invoke(argument0):
                        return unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_b8bebea9a2(state, _Cell(argument0))
                    def clone():
                        return value_13()
                    return _Function(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_b8bebea9a2, invoke, clone, state._function_code(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_b8bebea9a2), (state, ))
                value_14 = _roots.keep(value_13())
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_15)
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

_linked_fn_packages_client_web_src_boot_client_ts_t_d282fd2e48 = False
def fn_packages_client_web_src_boot_client_ts_t_d282fd2e48(state, local_t2p_l286_8dc26dbca8_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_d282fd2e48"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_d282fd2e48, unit_a28d0c353178, unit_cab6e4404491, unit_ea5f73aae547, unit_eb829ee37b31
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_d282fd2e48:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_6 as unit_cab6e4404491
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_3 as unit_ea5f73aae547
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_packages_client_web_src_boot_client_ts_t_d282fd2e48 = True
    with state._heap.frame(state, (local_t2p_l286_8dc26dbca8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l286_8dc26dbca8_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTruthy_133311____8408490ece(state, value_5)
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l286_8dc26dbca8_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        def value_9():
                            def invoke(argument0):
                                return unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_6e61b26e3b(state, _Cell(argument0))
                            def clone():
                                return value_9()
                            return _Function(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_6e61b26e3b, invoke, clone, state._function_code(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_6e61b26e3b), (state, ))
                        value_10 = _roots.keep(value_9())
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_11)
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
                else:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l286_8dc26dbca8_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        def value_15():
                            def invoke(argument0):
                                return unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_4488af3ee6(state, _Cell(argument0))
                            def clone():
                                return value_15()
                            return _Function(unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_4488af3ee6, invoke, clone, state._function_code(unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_4488af3ee6), (state, ))
                        value_16 = _roots.keep(value_15())
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_17)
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

_linked_fn_packages_client_web_src_boot_client_ts_t_003996401f = False
def fn_packages_client_web_src_boot_client_ts_t_003996401f(state, local_t2p_l346_6915abd1f2_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_003996401f"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_003996401f, unit_a28d0c353178, unit_f31d911e58cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_003996401f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_d as unit_f31d911e58cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_003996401f = True
    with state._heap.frame(state, (local_t2p_l346_6915abd1f2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l346_6915abd1f2_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("ctx_4738")
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l346_6915abd1f2_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, value_4, value_8)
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
                value_10 = local_t2p_l346_6915abd1f2_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_8da57e85d3(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_8da57e85d3, invoke, clone, state._function_code(unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_8da57e85d3), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_14)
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

_linked_fn_packages_client_web_src_boot_client_ts_t_2573759268 = False
def fn_packages_client_web_src_boot_client_ts_t_2573759268(state, local_t2p_l351_b2d5fd1391_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_2573759268"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_2573759268, unit_a28d0c353178, unit_f31d911e58cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_2573759268:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_d as unit_f31d911e58cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_2573759268 = True
    with state._heap.frame(state, (local_t2p_l351_b2d5fd1391_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l351_b2d5fd1391_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_e1ff12544f(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_e1ff12544f, invoke, clone, state._function_code(unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_e1ff12544f), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_3, value_6, value_7)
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
