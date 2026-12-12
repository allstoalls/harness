# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_web_document_t_0317856897 = False
def fn_t2p_main_apps_desktop_src_web_document_t_0317856897(state, local_t2p_l21988_1ec01bc14c_0, local_t2p_l21989_435635c5f0_1):
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_0317856897"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_0317856897, unit_0016c83a1c07, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_0317856897:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_3 as unit_0016c83a1c07
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_0317856897 = True
    with state._heap.frame(state, (local_t2p_l21988_1ec01bc14c_0, local_t2p_l21989_435635c5f0_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21988_1ec01bc14c_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l21989_435635c5f0_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_3067___a93cfee9ba(state, value_5, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l21990_9fbd2f5ec4_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_12 = local_t2p_l21990_9fbd2f5ec4_8.get()
                            _roots.operands[-1].append(value_12)
                            value_13 = _Cell(value_12)
                            _roots.operands[-1].append(value_13)
                            value_14 = _Cell("@t2:async:3188:3212:parameterInput")
                            _roots.operands[-1].append(value_14)
                            value_15 = local_t2p_l21989_435635c5f0_1.get()
                            _roots.operands[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _roots.operands[-1].append(value_16)
                            value_17 = _Cell(0.0)
                            _roots.operands[-1].append(value_17)
                            value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_16, value_17)
                            _roots.operands[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _roots.operands[-1].append(value_19)
                            value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_6577____e193f51a31(state, value_13, value_14, value_19)
                        with _roots.heap.statement_context:
                            value_21 = local_t2p_l21990_9fbd2f5ec4_8.get()
                            _roots.operands[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _roots.operands[-1].append(value_22)
                            value_23 = _Cell("@t2:async:3214:3225:parameterInput")
                            _roots.operands[-1].append(value_23)
                            value_24 = local_t2p_l21989_435635c5f0_1.get()
                            _roots.operands[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _roots.operands[-1].append(value_25)
                            value_26 = _Cell(1.0)
                            _roots.operands[-1].append(value_26)
                            value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_25, value_26)
                            _roots.operands[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _roots.operands[-1].append(value_28)
                            value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_6577____e193f51a31(state, value_22, value_23, value_28)
                        with _roots.heap.statement_context:
                            value_30 = local_t2p_l21990_9fbd2f5ec4_8.get()
                            _roots.operands[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _roots.operands[-1].append(value_31)
                            value_32 = _Cell("cookies_3188")
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell("cookies")
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell(True)
                            _roots.operands[-1].append(value_34)
                            value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_31, value_32, value_33, value_34)
                        with _roots.heap.statement_context:
                            value_36 = local_t2p_l21990_9fbd2f5ec4_8.get()
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell("url_3214")
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell("url")
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(True)
                            _roots.operands[-1].append(value_40)
                            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_37, value_38, value_39, value_40)
                        with _roots.heap.statement_context:
                            value_42 = local_t2p_l21990_9fbd2f5ec4_8.get()
                            _roots.operands[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _roots.operands[-1].append(value_43)
                            def value_44():
                                def invoke(argument0):
                                    return unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_975cfd71be(state, _Cell(argument0))
                                def clone():
                                    return value_44()
                                return _Function(unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_975cfd71be, invoke, clone, state._function_code(unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_975cfd71be), (state, ))
                            value_45 = _roots.keep(value_44())
                            value_46 = _Cell(value_45)
                            _roots.operands[-1].append(value_46)
                            value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_13793____9b9ea7ff9f(state, value_43, value_46)
                            _roots.operands[-1].append(value_47)
                            raise _Return(value_47)
                    except _Thrown as value_11:
                        if value_11.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l21991_bb4db9341b_47 = _roots.bind(_Cell(value_11.value))
                                with _roots.heap.statement_context:
                                    value_49 = local_t2p_l21990_9fbd2f5ec4_8.get()
                                    _roots.operands[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _roots.operands[-1].append(value_50)
                                    value_51 = local_t2p_l21991_bb4db9341b_47.get()
                                    _roots.operands[-1].append(value_51)
                                    value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                                    _roots.operands[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _roots.operands[-1].append(value_53)
                                    value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_50, value_53)
                                with _roots.heap.statement_context:
                                    value_55 = local_t2p_l21990_9fbd2f5ec4_8.get()
                                    _roots.operands[-1].append(value_55)
                                    value_56 = _Cell(value_55)
                                    _roots.operands[-1].append(value_56)
                                    value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_7839____f38b064867(state, value_56)
                                    _roots.operands[-1].append(value_57)
                                    raise _Return(value_57)
                        else:
                            raise
                except BaseException as value_11:
                    value_10 = value_11
                if not isinstance(value_10, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_10):
                            pass
                    except BaseException as value_11:
                        value_10 = value_11
                if value_10 is not None:
                    raise value_10
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_a74507f56b = False
def fn_t2p_main_apps_desktop_src_web_document_t_a74507f56b(state, local_t2p_l22021_4bffd07885_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_a74507f56b"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_a74507f56b, unit_5e91689f0f2f, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_a74507f56b:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_1 as unit_5e91689f0f2f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_a74507f56b = True
    with state._heap.frame(state, (local_t2p_l22021_4bffd07885_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22021_4bffd07885_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_1809f1ddd4(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_1809f1ddd4, invoke, clone, state._function_code(unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_1809f1ddd4), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(0.0)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_10228____cf41715a02(state, value_3, value_6, value_7)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_c2cb4c68dc = False
def fn_t2p_main_apps_desktop_src_web_document_t_c2cb4c68dc(state, local_t2p_l22023_f663d37b78_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_c2cb4c68dc"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_c2cb4c68dc, unit_652154849734, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_c2cb4c68dc:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_e as unit_652154849734
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_c2cb4c68dc = True
    with state._heap.frame(state, (local_t2p_l22023_f663d37b78_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22023_f663d37b78_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l22023_f663d37b78_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("error_1443")
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22023_f663d37b78_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_652154849734.fn_t2p_main_apps_desktop_src_web_document_t_fd2fc61ab0(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_652154849734.fn_t2p_main_apps_desktop_src_web_document_t_fd2fc61ab0, invoke, clone, state._function_code(unit_652154849734.fn_t2p_main_apps_desktop_src_web_document_t_fd2fc61ab0), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_acfb0139e9 = False
def fn_t2p_main_apps_desktop_src_web_document_t_acfb0139e9(state, local_t2p_l22039_e756fcc746_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_acfb0139e9"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_acfb0139e9, unit_0016c83a1c07, unit_7124c91980c3, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_acfb0139e9:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_3 as unit_0016c83a1c07
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_d as unit_7124c91980c3
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_acfb0139e9 = True
    with state._heap.frame(state, (local_t2p_l22039_e756fcc746_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22039_e756fcc746_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return unit_7124c91980c3.fn_t2p_main_apps_desktop_src_web_document_t_fb399ac2ac(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(unit_7124c91980c3.fn_t2p_main_apps_desktop_src_web_document_t_fb399ac2ac, invoke, clone, state._function_code(unit_7124c91980c3.fn_t2p_main_apps_desktop_src_web_document_t_fb399ac2ac), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_11335___542c7ba3f0(state, value_3, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l22039_e756fcc746_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10():
                    def invoke(argument0):
                        return unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_925fb7d0cb(state, _Cell(argument0))
                    def clone():
                        return value_10()
                    return _Function(unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_925fb7d0cb, invoke, clone, state._function_code(unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_925fb7d0cb), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_9, value_12)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_15a6187409 = False
def fn_t2p_main_apps_desktop_src_web_document_t_15a6187409(state, local_t2p_l22142_bcf610c0fc_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_15a6187409"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_15a6187409, unit_18a5f6f2a156, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_15a6187409:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_6 as unit_18a5f6f2a156
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_15a6187409 = True
    with state._heap.frame(state, (local_t2p_l22142_bcf610c0fc_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22142_bcf610c0fc_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("name_3296")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l22142_bcf610c0fc_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22142_bcf610c0fc_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_f4c4fddc9f(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_f4c4fddc9f, invoke, clone, state._function_code(unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_f4c4fddc9f), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_1afa919969 = False
def fn_t2p_main_apps_desktop_src_web_document_t_1afa919969(state):
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_1afa919969"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_1afa919969, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_1afa919969:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_1afa919969 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("BOOT")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_52e4a70215 = False
def fn_t2p_main_apps_desktop_src_web_document_t_52e4a70215(state):
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_52e4a70215"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_52e4a70215, unit_c9f498e38315
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_52e4a70215:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_0 as unit_c9f498e38315
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_52e4a70215 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_c9f498e38315.fn_t2p_main_apps_desktop_src_web_document_t_133a372612(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
