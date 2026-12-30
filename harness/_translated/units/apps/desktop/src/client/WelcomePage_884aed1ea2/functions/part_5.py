# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_apps_desktop_src_client_WelcomePage_tsx__238fd9d347 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__238fd9d347(state, local_t2p_l33979_de45a90336_0, local_t2p_l33980_156e8fe352_1, local_t2p_l33981_4b30fe461a_2, local_t2p_l33982_9d44a76927_3, local_t2p_l33983_1d10c98d8f_4, local_t2p_l33984_49224296bc_5, local_t2p_l33985_7dc008ea05_6, local_t2p_l33986_1c6fb6b7fc_7, local_t2p_l33987_f571d713ca_8, local_t2p_l33988_cfb9237dbf_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__238fd9d347"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__238fd9d347, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__238fd9d347:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__238fd9d347 = True
    with state._heap.frame(state, (local_t2p_l33979_de45a90336_0, local_t2p_l33980_156e8fe352_1, local_t2p_l33981_4b30fe461a_2, local_t2p_l33982_9d44a76927_3, local_t2p_l33983_1d10c98d8f_4, local_t2p_l33984_49224296bc_5, local_t2p_l33985_7dc008ea05_6, local_t2p_l33986_1c6fb6b7fc_7, local_t2p_l33987_f571d713ca_8, local_t2p_l33988_cfb9237dbf_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l33988_cfb9237dbf_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_12, value_14)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__d7e2ee0ca2 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__d7e2ee0ca2(state, local_t2p_l34191_d713b2b29e_0, local_t2p_l34192_d1e6844ec2_1, local_t2p_l34193_cab71a93e3_2, local_t2p_l34194_14ec67b034_3, local_t2p_l34195_b74001bf6c_4, local_t2p_l34196_0ad9d21bfd_5, local_t2p_l34197_ba186ff0d2_6, local_t2p_l34198_1d145bafea_7, local_t2p_l34199_38c51f5bcd_8, local_t2p_l34200_f20ce3d04d_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__d7e2ee0ca2"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d7e2ee0ca2, unit_740b8e740103, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d7e2ee0ca2:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_6 as unit_740b8e740103
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d7e2ee0ca2 = True
    with state._heap.frame(state, (local_t2p_l34191_d713b2b29e_0, local_t2p_l34192_d1e6844ec2_1, local_t2p_l34193_cab71a93e3_2, local_t2p_l34194_14ec67b034_3, local_t2p_l34195_b74001bf6c_4, local_t2p_l34196_0ad9d21bfd_5, local_t2p_l34197_ba186ff0d2_6, local_t2p_l34198_1d145bafea_7, local_t2p_l34199_38c51f5bcd_8, local_t2p_l34200_f20ce3d04d_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l34200_f20ce3d04d_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("value_3757")
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l34200_f20ce3d04d_9.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_12, value_13, value_17)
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
                value_19 = local_t2p_l34200_f20ce3d04d_9.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l34191_d713b2b29e_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._copy_722c8d56560652(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l34192_d1e6844ec2_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l34193_cab71a93e3_2.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l34194_14ec67b034_3.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l34195_b74001bf6c_4.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l34196_0ad9d21bfd_5.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l34197_ba186ff0d2_6.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l34198_1d145bafea_7.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l34199_38c51f5bcd_8.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                def value_40(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__759c18db98(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_41 = capture0.get()
                        value_42 = _storage._copy_722c8d56560652(value_41, True)
                        value_43 = _Cell(value_42)
                        value_44 = capture1.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture2.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture3.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture4.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture5.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture6.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture7.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture8.get()
                        value_59 = _Cell(value_58)
                        return value_40(value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59)
                    return _Function(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__759c18db98, invoke, clone, state._function_code(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__759c18db98), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_60 = _roots.keep(value_40(value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39))
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_61)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__00d225aebd = False
def fn_apps_desktop_src_client_WelcomePage_tsx__00d225aebd(state, local_t2p_l34358_4ceeb3f1ec_0, local_t2p_l34359_e7d1f94d17_1, local_t2p_l34360_a944fb876c_2, local_t2p_l34361_7f22e9c889_3, local_t2p_l34362_6313835656_4, local_t2p_l34363_8cf9996549_5, local_t2p_l34364_36fa0949c7_6, local_t2p_l34365_049ec15158_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__00d225aebd"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__00d225aebd, unit_a28d0c353178, unit_a3f5c78ce292, unit_fccad12361b2
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__00d225aebd:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_2 as unit_fccad12361b2
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__00d225aebd = True
    with state._heap.frame(state, (local_t2p_l34358_4ceeb3f1ec_0, local_t2p_l34359_e7d1f94d17_1, local_t2p_l34360_a944fb876c_2, local_t2p_l34361_7f22e9c889_3, local_t2p_l34362_6313835656_4, local_t2p_l34363_8cf9996549_5, local_t2p_l34364_36fa0949c7_6, local_t2p_l34365_049ec15158_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34365_049ec15158_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l34364_36fa0949c7_6.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("current")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_10, value_17)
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
                value_19 = local_t2p_l34365_049ec15158_7.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l34358_4ceeb3f1ec_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._copy_722c8d56560652(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l34359_e7d1f94d17_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l34360_a944fb876c_2.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l34361_7f22e9c889_3.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l34362_6313835656_4.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l34363_8cf9996549_5.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l34364_36fa0949c7_6.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                def value_36(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__f542742f1c(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_37 = capture0.get()
                        value_38 = _storage._copy_722c8d56560652(value_37, True)
                        value_39 = _Cell(value_38)
                        value_40 = capture1.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture2.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture3.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture4.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture5.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture6.get()
                        value_51 = _Cell(value_50)
                        return value_36(value_39, value_41, value_43, value_45, value_47, value_49, value_51)
                    return _Function(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__f542742f1c, invoke, clone, state._function_code(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__f542742f1c), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_52 = _roots.keep(value_36(value_23, value_25, value_27, value_29, value_31, value_33, value_35))
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_53)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__768efd5f6e = False
def fn_apps_desktop_src_client_WelcomePage_tsx__768efd5f6e(state, local_t2p_l34589_af9918f80b_0, local_t2p_l34590_2251cfc5c4_1, local_t2p_l34591_c27c62797a_2, local_t2p_l34592_36603db933_3, local_t2p_l34593_0499a5b4e0_4, local_t2p_l34594_82f33edb5b_5, local_t2p_l34595_bf9e7ed89a_6, local_t2p_l34596_ec44d9306c_7, local_t2p_l34597_3628b3a938_8) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__768efd5f6e"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__768efd5f6e, unit_a28d0c353178, unit_be0ea09531ef
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__768efd5f6e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_7 as unit_be0ea09531ef
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__768efd5f6e = True
    with state._heap.frame(state, (local_t2p_l34589_af9918f80b_0, local_t2p_l34590_2251cfc5c4_1, local_t2p_l34591_c27c62797a_2, local_t2p_l34592_36603db933_3, local_t2p_l34593_0499a5b4e0_4, local_t2p_l34594_82f33edb5b_5, local_t2p_l34595_bf9e7ed89a_6, local_t2p_l34596_ec44d9306c_7, local_t2p_l34597_3628b3a938_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l34597_3628b3a938_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l34589_af9918f80b_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l34590_2251cfc5c4_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l34591_c27c62797a_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l34592_36603db933_3.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l34593_0499a5b4e0_4.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l34594_82f33edb5b_5.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l34595_bf9e7ed89a_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l34596_ec44d9306c_7.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                def value_29(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__46d293b690(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _storage._copy_722c8d56560652(value_30, True)
                        value_32 = _Cell(value_31)
                        value_33 = capture1.get()
                        value_34 = _Cell(value_33)
                        value_35 = capture2.get()
                        value_36 = _Cell(value_35)
                        value_37 = capture3.get()
                        value_38 = _Cell(value_37)
                        value_39 = capture4.get()
                        value_40 = _Cell(value_39)
                        value_41 = capture5.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture6.get()
                        value_44 = _Cell(value_43)
                        value_45 = capture7.get()
                        value_46 = _Cell(value_45)
                        return value_29(value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46)
                    return _Function(unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__46d293b690, invoke, clone, state._function_code(unit_be0ea09531ef.fn_apps_desktop_src_client_WelcomePage_tsx__46d293b690), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_47 = _roots.keep(value_29(value_14, value_16, value_18, value_20, value_22, value_24, value_26, value_28))
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_48)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__eb89d82288 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__eb89d82288(state, local_t2p_l34645_dba6d9ba94_0, local_t2p_l34646_ea5477758c_1, local_t2p_l34647_f03f81dcb0_2, local_t2p_l34648_97cf4259b4_3, local_t2p_l34649_6b8aafeb8c_4, local_t2p_l34650_26e04cb87f_5, local_t2p_l34651_02518fe5b9_6, local_t2p_l34652_8de214ad54_7, local_t2p_l34653_d0bf4ac99f_8) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__eb89d82288"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__eb89d82288, unit_47c3e1db9f26, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__eb89d82288:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_3 as unit_47c3e1db9f26
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__eb89d82288 = True
    with state._heap.frame(state, (local_t2p_l34645_dba6d9ba94_0, local_t2p_l34646_ea5477758c_1, local_t2p_l34647_f03f81dcb0_2, local_t2p_l34648_97cf4259b4_3, local_t2p_l34649_6b8aafeb8c_4, local_t2p_l34650_26e04cb87f_5, local_t2p_l34651_02518fe5b9_6, local_t2p_l34652_8de214ad54_7, local_t2p_l34653_d0bf4ac99f_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l34653_d0bf4ac99f_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    try:
                        value_12 = local_t2p_l34645_dba6d9ba94_0.get()
                        value_13 = _storage._copy_722c8d56560652(value_12, False)
                        local_t2p_l34654_d33ae7f21a_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l34654_d33ae7f21a_13)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l34654_d33ae7f21a_13
                        value_16 = _storage._copy_722c8d56560652(value_15, False)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = "startSignIn"
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_17, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l34655_01b8ce3950_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l34655_01b8ce3950_21)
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
                        value_23 = local_t2p_l34654_d33ae7f21a_13
                        value_24 = _storage._copy_722c8d56560652(value_23, False)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l34655_01b8ce3950_21
                        value_27 = _storage._copy_722c8d56560652(value_26, False)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_25, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l34656_02d14f15fd_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l34656_02d14f15fd_29)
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
                    value_31 = local_t2p_l34656_02d14f15fd_29
                    value_32 = _storage._copy_722c8d56560652(value_31, False)
                    _stmt_stack[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l34654_d33ae7f21a_13
                    value_35 = _storage._copy_722c8d56560652(value_34, False)
                    _stmt_stack[-1].append(value_35)
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l34655_01b8ce3950_21
                    value_38 = _storage._copy_722c8d56560652(value_37, False)
                    _stmt_stack[-1].append(value_38)
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    with _roots.heap.scope_context:
                        try:
                            value_40 = _Vector([], 0)
                            local_t2p_l34657_afab14d042_40 = _roots.bind(_Cell(value_40))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_42 = _roots.keep(local_t2p_l34657_afab14d042_40)
                        value_43 = value_42
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_33, value_36, value_39, value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = value_45
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_11, value_47)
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
                value_49 = local_t2p_l34653_d0bf4ac99f_8.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l34645_dba6d9ba94_0.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _storage._copy_722c8d56560652(value_51, False)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l34646_ea5477758c_1.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l34647_f03f81dcb0_2.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l34648_97cf4259b4_3.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l34649_6b8aafeb8c_4.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l34650_26e04cb87f_5.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l34651_02518fe5b9_6.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l34652_8de214ad54_7.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                def value_68(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__4d3e4baa98(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_69 = capture0.get()
                        value_70 = _storage._copy_722c8d56560652(value_69, True)
                        value_71 = _Cell(value_70)
                        value_72 = capture1.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture2.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture3.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture4.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture5.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture6.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture7.get()
                        value_85 = _Cell(value_84)
                        return value_68(value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85)
                    return _Function(unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__4d3e4baa98, invoke, clone, state._function_code(unit_47c3e1db9f26.fn_apps_desktop_src_client_WelcomePage_tsx__4d3e4baa98), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_86 = _roots.keep(value_68(value_53, value_55, value_57, value_59, value_61, value_63, value_65, value_67))
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_50, value_87)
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

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__d6e4dde852 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__d6e4dde852(state, local_t2p_l34897_bfb26944b7_0, local_t2p_l34898_1b862472a5_1, local_t2p_l34899_fa16873002_2, local_t2p_l34900_e3a07476cd_3, local_t2p_l34901_d76701d3fb_4, local_t2p_l34902_bfc91925f9_5, local_t2p_l34903_242edd4c77_6, local_t2p_l34904_ec64b30013_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__d6e4dde852"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d6e4dde852, unit_6722b0d80339, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d6e4dde852:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_f as unit_6722b0d80339
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d6e4dde852 = True
    with state._heap.frame(state, (local_t2p_l34897_bfb26944b7_0, local_t2p_l34898_1b862472a5_1, local_t2p_l34899_fa16873002_2, local_t2p_l34900_e3a07476cd_3, local_t2p_l34901_d76701d3fb_4, local_t2p_l34902_bfc91925f9_5, local_t2p_l34903_242edd4c77_6, local_t2p_l34904_ec64b30013_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l34904_ec64b30013_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l34897_bfb26944b7_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l34898_1b862472a5_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l34899_fa16873002_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l34900_e3a07476cd_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l34901_d76701d3fb_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l34902_bfc91925f9_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l34903_242edd4c77_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                def value_26(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7):
                        return unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__d6286a4ce4(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                    def clone():
                        value_27 = capture0.get()
                        value_28 = _storage._copy_722c8d56560652(value_27, True)
                        value_29 = _Cell(value_28)
                        value_30 = capture1.get()
                        value_31 = _Cell(value_30)
                        value_32 = capture2.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture3.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture4.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture5.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture6.get()
                        value_41 = _Cell(value_40)
                        return value_26(value_29, value_31, value_33, value_35, value_37, value_39, value_41)
                    return _Function(unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__d6286a4ce4, invoke, clone, state._function_code(unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__d6286a4ce4), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_42 = _roots.keep(value_26(value_13, value_15, value_17, value_19, value_21, value_23, value_25))
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_43)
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
