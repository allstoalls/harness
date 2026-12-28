# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_client_ts_a_ee016c2dfb = False
def fn_packages_client_web_src_boot_client_ts_a_ee016c2dfb(state, local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1):
    "Generated function: fn_packages_client_web_src_boot_client_ts_a_ee016c2dfb"
    global _linked_fn_packages_client_web_src_boot_client_ts_a_ee016c2dfb, unit_a28d0c353178, unit_d2858cf93062, unit_f27a6b9cd6f7
    if not _linked_fn_packages_client_web_src_boot_client_ts_a_ee016c2dfb:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_4 as unit_d2858cf93062
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_packages_client_web_src_boot_client_ts_a_ee016c2dfb = True
    with state._heap.frame(state, (local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l5_b0cb50bf84_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l6_67104717c4_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l7_cf2c831fd4_7 = value_7
                _roots.scopes[-1].append(local_t2p_l7_cf2c831fd4_7)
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
                value_9 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l7_cf2c831fd4_7
                            value_12 = _Cell(value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = _Cell("@t2:async:4738:4750:parameterInput")
                            _stmt_stack[-1].append(value_13)
                            value_14 = local_t2p_l6_67104717c4_1.get()
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(0.0)
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_15, value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_12, value_13, value_18)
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
                            value_20 = local_t2p_l7_cf2c831fd4_7
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell("@t2:async:4754:4802:parameterInput")
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l6_67104717c4_1.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(1.0)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_24, value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_21, value_22, value_27)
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
                            value_29 = local_t2p_l7_cf2c831fd4_7
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell("@t2:async:4806:4878:parameterInput")
                            _stmt_stack[-1].append(value_31)
                            value_32 = local_t2p_l6_67104717c4_1.get()
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(2.0)
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_33, value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_30, value_31, value_36)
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
                            value_38 = local_t2p_l7_cf2c831fd4_7
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell("ctx_4738")
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell("ctx")
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(True)
                            _stmt_stack[-1].append(value_42)
                            value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_39, value_40, value_41, value_42)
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
                            value_44 = local_t2p_l7_cf2c831fd4_7
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell("modules_4754")
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell("modules")
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(True)
                            _stmt_stack[-1].append(value_48)
                            value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_45, value_46, value_47, value_48)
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
                            value_50 = local_t2p_l7_cf2c831fd4_7
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell("warn_4806")
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell("warn")
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(True)
                            _stmt_stack[-1].append(value_54)
                            value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_51, value_52, value_53, value_54)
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
                            value_56 = local_t2p_l7_cf2c831fd4_7
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            def value_58():
                                def invoke(argument0):
                                    return unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_e9f8deb928(state, _Cell(argument0))
                                def clone():
                                    return value_58()
                                return _Function(unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_e9f8deb928, invoke, clone, state._function_code(unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_e9f8deb928), (state, ))
                            value_59 = _roots.keep(value_58())
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_57, value_60)
                            _stmt_stack[-1].append(value_61)
                            raise _Return(value_61)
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
                    except _Thrown as value_10:
                        if value_10.type_key == "_exception_1aae260824799b":
                            with _roots.heap.scope_context:
                                local_t2p_l8_73d7c64049_61 = _roots.bind(_Cell(value_10.value))
                                _stmt_stack.append([])
                                try:
                                    value_63 = local_t2p_l7_cf2c831fd4_7
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = local_t2p_l8_73d7c64049_61.get()
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_64, value_66)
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
                                    value_68 = local_t2p_l7_cf2c831fd4_7
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_69)
                                    _stmt_stack[-1].append(value_70)
                                    raise _Return(value_70)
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
                            raise
                except BaseException as value_10:
                    value_9 = value_10
                if not isinstance(value_9, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_9):
                            pass
                    except BaseException as value_10:
                        value_9 = value_10
                if value_9 is not None:
                    raise value_9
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

_linked_fn_packages_client_web_src_boot_client_ts_t_88ce5b231e = False
def fn_packages_client_web_src_boot_client_ts_t_88ce5b231e(state, local_t2p_l37_91a9f6584d_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_88ce5b231e"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_88ce5b231e, unit_93e4950c2289, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_88ce5b231e:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_a as unit_93e4950c2289
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_88ce5b231e = True
    with state._heap.frame(state, (local_t2p_l37_91a9f6584d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l37_91a9f6584d_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_c02abf8e0a(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_c02abf8e0a, invoke, clone, state._function_code(unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_c02abf8e0a), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_6)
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

_linked_fn_packages_client_web_src_boot_client_ts_t_f30e348f5a = False
def fn_packages_client_web_src_boot_client_ts_t_f30e348f5a(state, local_t2p_l48_6e13c3f6c3_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_f30e348f5a"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_f30e348f5a, unit_a28d0c353178, unit_f14490d39ac4
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_f30e348f5a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_8 as unit_f14490d39ac4
        _linked_fn_packages_client_web_src_boot_client_ts_t_f30e348f5a = True
    with state._heap.frame(state, (local_t2p_l48_6e13c3f6c3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l48_6e13c3f6c3_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l48_6e13c3f6c3_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0):
                        return unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_4d70efe0eb(state, _Cell(argument0))
                    def clone():
                        return value_8()
                    return _Function(unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_4d70efe0eb, invoke, clone, state._function_code(unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_4d70efe0eb), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_7, value_10)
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

_linked_fn_packages_client_web_src_boot_client_ts_t_d16db44648 = False
def fn_packages_client_web_src_boot_client_ts_t_d16db44648(state, local_t2p_l102_cfdbf1cea5_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_d16db44648"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_d16db44648, unit_a28d0c353178, unit_ea5f73aae547
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_d16db44648:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_3 as unit_ea5f73aae547
        _linked_fn_packages_client_web_src_boot_client_ts_t_d16db44648 = True
    with state._heap.frame(state, (local_t2p_l102_cfdbf1cea5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l102_cfdbf1cea5_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l102_cfdbf1cea5_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0):
                        return unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_dc083ce743(state, _Cell(argument0))
                    def clone():
                        return value_8()
                    return _Function(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_dc083ce743, invoke, clone, state._function_code(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_dc083ce743), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_7, value_10)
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

_linked_fn_packages_client_web_src_boot_client_ts_t_2742918379 = False
def fn_packages_client_web_src_boot_client_ts_t_2742918379(state, local_t2p_l164_eedf7b2887_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_2742918379"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_2742918379, unit_a28d0c353178, unit_d2858cf93062
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_2742918379:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_4 as unit_d2858cf93062
        _linked_fn_packages_client_web_src_boot_client_ts_t_2742918379 = True
    with state._heap.frame(state, (local_t2p_l164_eedf7b2887_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l164_eedf7b2887_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("lines_6121")
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l164_eedf7b2887_0.get()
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
                value_10 = local_t2p_l164_eedf7b2887_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_a5225424c5(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_a5225424c5, invoke, clone, state._function_code(unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_a5225424c5), (state, ))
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

_linked_fn_packages_client_web_src_boot_client_ts_t_96359336eb = False
def fn_packages_client_web_src_boot_client_ts_t_96359336eb(state, local_t2p_l219_02df5149c4_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_96359336eb"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_96359336eb, unit_a28d0c353178, unit_e1a6172a35cc, unit_e5795a3a2abf, unit_f27a6b9cd6f7
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_96359336eb:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_7 as unit_e1a6172a35cc
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_0 as unit_e5795a3a2abf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_packages_client_web_src_boot_client_ts_t_96359336eb = True
    with state._heap.frame(state, (local_t2p_l219_02df5149c4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l219_02df5149c4_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("isRequired")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(1.0)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                def value_9():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_d670384422(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_9()
                    return _Function(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_d670384422, invoke, clone, state._function_code(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_d670384422), (state, ))
                value_10 = _roots.keep(value_9())
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSourceCallable_69130____6efd203900(state, value_4, value_5, value_6, value_7, value_8, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_13)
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
                value_15 = local_t2p_l219_02df5149c4_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke(argument0):
                        return unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_a36031b446(state, _Cell(argument0))
                    def clone():
                        return value_17()
                    return _Function(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_a36031b446, invoke, clone, state._function_code(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_a36031b446), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_16, value_19)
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

_linked_fn_packages_client_web_src_boot_client_ts_t_de6fd04eef = False
def fn_packages_client_web_src_boot_client_ts_t_de6fd04eef(state, local_t2p_l222_6f0d581dde_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_de6fd04eef"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_de6fd04eef, unit_4d89f1d7a209, unit_a28d0c353178, unit_ac2a4879f67a, unit_cab6e4404491, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_de6fd04eef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_6 as unit_cab6e4404491
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_de6fd04eef = True
    with state._heap.frame(state, (local_t2p_l222_6f0d581dde_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l222_6f0d581dde_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l222_6f0d581dde_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("failures_4907")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("length")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = 0.0
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_12,))
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsStrictEqual_116449____9c1f7bba35(state, value_11, value_14)
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_16,))
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_18)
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
                value_20 = local_t2p_l222_6f0d581dde_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                def value_22():
                    def invoke(argument0):
                        return unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_5bc3cd5e22(state, _Cell(argument0))
                    def clone():
                        return value_22()
                    return _Function(unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_5bc3cd5e22, invoke, clone, state._function_code(unit_cab6e4404491.fn_packages_client_web_src_boot_client_ts_t_5bc3cd5e22), (state, ))
                value_23 = _roots.keep(value_22())
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_21, value_24)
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

_linked_fn_packages_client_web_src_boot_client_ts_t_0a994fb011 = False
def fn_packages_client_web_src_boot_client_ts_t_0a994fb011(state, local_t2p_l325_70cef00322_0) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_0a994fb011"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_0a994fb011, unit_73e301235121, unit_a28d0c353178, unit_e1a6172a35cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_0a994fb011:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_7 as unit_e1a6172a35cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_0a994fb011 = True
    with state._heap.frame(state, (local_t2p_l325_70cef00322_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l325_70cef00322_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l326_c078a6d1d4_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l326_c078a6d1d4_4)
                    value_7 = value_6
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_63846____2787535973(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_10)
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
                value_12 = local_t2p_l325_70cef00322_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                def value_14():
                    def invoke(argument0):
                        return unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_92feb3853b(state, _Cell(argument0))
                    def clone():
                        return value_14()
                    return _Function(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_92feb3853b, invoke, clone, state._function_code(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_92feb3853b), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_16)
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
