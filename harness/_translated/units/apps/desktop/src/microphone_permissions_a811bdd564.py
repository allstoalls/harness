# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_microphone_per_3c78df97ea = False
def fn_t2p_main_apps_desktop_src_microphone_per_3c78df97ea(state, local_t2p_l21690_94cc018e4f_0, local_t2p_l21691_b7e4ebea16_1, local_t2p_l21692_9040175d39_2, local_t2p_l21693_d97ecf95ef_3):
    "Generated function: fn_t2p_main_apps_desktop_src_microphone_per_3c78df97ea"
    global _linked_fn_t2p_main_apps_desktop_src_microphone_per_3c78df97ea, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_microphone_per_3c78df97ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_microphone_per_3c78df97ea = True
    with state._heap.frame(state, (local_t2p_l21690_94cc018e4f_0, local_t2p_l21691_b7e4ebea16_1, local_t2p_l21692_9040175d39_2, local_t2p_l21693_d97ecf95ef_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_7 = _Cell("parsed")
                                _roots.operands[-1].append(value_7)
                                value_8 = _Cell(False)
                                _roots.operands[-1].append(value_8)
                                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_7, value_8)
                                _roots.operands[-1].append(value_9)
                                local_t2p_l21694_e4afeb24ed_9 = _roots.bind(_Cell(value_9))
                            with _roots.heap.statement_context:
                                value_11 = local_t2p_l21694_e4afeb24ed_9.get()
                                _roots.operands[-1].append(value_11)
                                value_12 = _Cell(value_11)
                                _roots.operands[-1].append(value_12)
                                value_13 = _Cell("URL")
                                _roots.operands[-1].append(value_13)
                                value_14 = _Cell(True)
                                _roots.operands[-1].append(value_14)
                                value_15 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_13, value_14)
                                _roots.operands[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _roots.operands[-1].append(value_16)
                                with _roots.heap.scope_context:
                                    try:
                                        value_17 = local_t2p_l21693_d97ecf95ef_3.get()
                                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                                        value_19 = _Cell(value_18)
                                        value_20 = _Vector([value_19], 1)
                                        local_t2p_l21695_faa914fdd9_20 = _roots.bind(_Cell(value_20))
                                    finally:
                                        _roots.heap.poll()
                                    value_22 = _roots.keep(local_t2p_l21695_faa914fdd9_20)
                                    value_23 = _roots.keep(value_22)
                                value_24 = _Cell(value_23)
                                _roots.operands[-1].append(value_24)
                                value_25 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_16, value_24)
                                _roots.operands[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _roots.operands[-1].append(value_26)
                                value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_12, value_26)
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_28 = local_t2p_l21694_e4afeb24ed_9.get()
                                        _roots.operands[-1].append(value_28)
                                        value_29 = _Cell(value_28)
                                        _roots.operands[-1].append(value_29)
                                        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_29)
                                        _roots.operands[-1].append(value_30)
                                        value_31 = _Cell(value_30)
                                        _roots.operands[-1].append(value_31)
                                        value_32 = _Cell("protocol")
                                        _roots.operands[-1].append(value_32)
                                        value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_31, value_32)
                                        _roots.operands[-1].append(value_33)
                                        value_34 = _Cell(value_33)
                                        _roots.operands[-1].append(value_34)
                                        value_35 = "dsh-app:"
                                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_35,))
                                        _roots.operands[-1].append(value_36)
                                        value_37 = _Cell(value_36)
                                        _roots.operands[-1].append(value_37)
                                        value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_34, value_37)
                                        value_39 = value_38
                                        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_39,))
                                        _roots.operands[-1].append(value_40)
                                        local_t2p_l21696_8c0122d66c_40 = _roots.bind(_Cell(value_40))
                                    value_42 = local_t2p_l21696_8c0122d66c_40.get()
                                    _roots.operands[-1].append(value_42)
                                    value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                                    _roots.operands[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _roots.operands[-1].append(value_44)
                                    value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_44)
                                    if value_45:
                                        value_47 = local_t2p_l21694_e4afeb24ed_9.get()
                                        _roots.operands[-1].append(value_47)
                                        value_48 = _Cell(value_47)
                                        _roots.operands[-1].append(value_48)
                                        value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_48)
                                        _roots.operands[-1].append(value_49)
                                        value_50 = _Cell(value_49)
                                        _roots.operands[-1].append(value_50)
                                        value_51 = _Cell("hostname")
                                        _roots.operands[-1].append(value_51)
                                        value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_50, value_51)
                                        _roots.operands[-1].append(value_52)
                                        value_53 = _Cell(value_52)
                                        _roots.operands[-1].append(value_53)
                                        value_54 = "app"
                                        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_54,))
                                        _roots.operands[-1].append(value_55)
                                        value_56 = _Cell(value_55)
                                        _roots.operands[-1].append(value_56)
                                        value_57 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_53, value_56)
                                        value_58 = value_57
                                        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_58,))
                                        _roots.operands[-1].append(value_59)
                                        value_46 = value_59
                                    else:
                                        value_60 = local_t2p_l21696_8c0122d66c_40.get()
                                        _roots.operands[-1].append(value_60)
                                        value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                                        _roots.operands[-1].append(value_61)
                                        value_46 = value_61
                                    value_62 = _roots.keep(value_46)
                                raise _Return(value_62)
                    except _Thrown as value_6:
                        if value_6.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l21697_0e8a698aa6_62 = _roots.bind(_Cell(value_6.value))
                                with _roots.heap.statement_context:
                                    value_64 = False
                                    value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_64,))
                                    _roots.operands[-1].append(value_65)
                                    raise _Return(value_65)
                        else:
                            raise
                except BaseException as value_6:
                    value_5 = value_6
                if not isinstance(value_5, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_5):
                            pass
                    except BaseException as value_6:
                        value_5 = value_6
                if value_5 is not None:
                    raise value_5
            with _roots.heap.statement_context:
                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_66)
                raise _Return(value_66)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_microphone_per_1a0469eacb = False
def fn_t2p_main_apps_desktop_src_microphone_per_1a0469eacb(state, local_t2p_l21698_7a1defbcd2_0, local_t2p_l21699_a7a3e83caa_1, local_t2p_l21700_640dd87c8c_2, local_t2p_l21701_0c02e5dfb3_3, local_t2p_l21702_547e4afc2d_4):
    "Generated function: fn_t2p_main_apps_desktop_src_microphone_per_1a0469eacb"
    global _linked_fn_t2p_main_apps_desktop_src_microphone_per_1a0469eacb, unit_232313f05355, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_microphone_per_1a0469eacb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_microphone_per_1a0469eacb = True
    with state._heap.frame(state, (local_t2p_l21698_7a1defbcd2_0, local_t2p_l21699_a7a3e83caa_1, local_t2p_l21700_640dd87c8c_2, local_t2p_l21701_0c02e5dfb3_3, local_t2p_l21702_547e4afc2d_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l21701_0c02e5dfb3_3.get()
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        local_t2p_l21703_72ad02c250_7 = _roots.bind(_Cell(value_7))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l21703_72ad02c250_7.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = "setPermissionCheckHandler"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_12,))
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_11, value_14)
                        _roots.operands[-1].append(value_15)
                        local_t2p_l21704_05a1fbb5c6_15 = _roots.bind(_Cell(value_15))
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l21703_72ad02c250_7.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l21704_05a1fbb5c6_15.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_19, value_22)
                        _roots.operands[-1].append(value_23)
                        local_t2p_l21705_97468a56fd_23 = _roots.bind(_Cell(value_23))
                    value_25 = local_t2p_l21705_97468a56fd_23.get()
                    _roots.operands[-1].append(value_25)
                    value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                    _roots.operands[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _roots.operands[-1].append(value_27)
                    value_28 = local_t2p_l21703_72ad02c250_7.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                    _roots.operands[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _roots.operands[-1].append(value_30)
                    value_31 = local_t2p_l21704_05a1fbb5c6_15.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                    _roots.operands[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _roots.operands[-1].append(value_33)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_34 = _Cell("")
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell(4.0)
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell("(contents, permission, origin, details) => {\n    if (permission !== 'media') return true\n    return contents != null && contents === primary() && details.isMainFrame\n      && applicationFrame(origin) && details.mediaType === 'audio'\n      && (process.platform !== 'darwin' || systemPreferences.getMediaAccessStatus('microphone') === 'granted')\n  }")
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell(False)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(True)
                            _roots.operands[-1].append(value_38)
                            value_39 = local_t2p_l21702_547e4afc2d_4.get()
                            _roots.operands[-1].append(value_39)
                            value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                            _roots.operands[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _roots.operands[-1].append(value_41)
                            def value_42(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return fn_t2p_main_apps_desktop_src_microphone_per_e7fbe4756c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_43 = capture0.get()
                                    value_44 = _storage._copy_37f69ecb266d05(value_43, True)
                                    value_45 = _Cell(value_44)
                                    return value_42(value_45)
                                return _Function(fn_t2p_main_apps_desktop_src_microphone_per_e7fbe4756c, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_microphone_per_e7fbe4756c), (state, capture0,))
                            value_46 = _roots.keep(value_42(value_41))
                            value_47 = _Cell(value_46)
                            _roots.operands[-1].append(value_47)
                            value_48 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_34, value_35, value_36, value_37, value_38, value_47)
                            _roots.operands[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _roots.operands[-1].append(value_49)
                            value_50 = _roots.keep(_Vector([value_49], 1))
                            local_t2p_l21706_2c702490e8_50 = _roots.bind(_Cell(value_50))
                        value_52 = _roots.keep(local_t2p_l21706_2c702490e8_50)
                        value_53 = _roots.keep(value_52)
                    value_54 = _Cell(value_53)
                    _roots.operands[-1].append(value_54)
                    value_55 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_27, value_30, value_33, value_54)
                    _roots.operands[-1].append(value_55)
                    value_56 = _roots.keep(value_55)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_57 = local_t2p_l21701_0c02e5dfb3_3.get()
                        value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                        local_t2p_l21707_cdab47dcbd_58 = _roots.bind(_Cell(value_58))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_60 = local_t2p_l21707_cdab47dcbd_58.get()
                        _roots.operands[-1].append(value_60)
                        value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                        _roots.operands[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _roots.operands[-1].append(value_62)
                        value_63 = "setPermissionRequestHandler"
                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_63,))
                        _roots.operands[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _roots.operands[-1].append(value_65)
                        value_66 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_62, value_65)
                        _roots.operands[-1].append(value_66)
                        local_t2p_l21708_a71fc95581_66 = _roots.bind(_Cell(value_66))
                    with _roots.heap.statement_context:
                        value_68 = local_t2p_l21707_cdab47dcbd_58.get()
                        _roots.operands[-1].append(value_68)
                        value_69 = _storage._copy_37f69ecb266d05(value_68, False)
                        _roots.operands[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _roots.operands[-1].append(value_70)
                        value_71 = local_t2p_l21708_a71fc95581_66.get()
                        _roots.operands[-1].append(value_71)
                        value_72 = _storage._copy_37f69ecb266d05(value_71, False)
                        _roots.operands[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _roots.operands[-1].append(value_73)
                        value_74 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_70, value_73)
                        _roots.operands[-1].append(value_74)
                        local_t2p_l21709_79614a9dbe_74 = _roots.bind(_Cell(value_74))
                    value_76 = local_t2p_l21709_79614a9dbe_74.get()
                    _roots.operands[-1].append(value_76)
                    value_77 = _storage._copy_37f69ecb266d05(value_76, False)
                    _roots.operands[-1].append(value_77)
                    value_78 = _Cell(value_77)
                    _roots.operands[-1].append(value_78)
                    value_79 = local_t2p_l21707_cdab47dcbd_58.get()
                    _roots.operands[-1].append(value_79)
                    value_80 = _storage._copy_37f69ecb266d05(value_79, False)
                    _roots.operands[-1].append(value_80)
                    value_81 = _Cell(value_80)
                    _roots.operands[-1].append(value_81)
                    value_82 = local_t2p_l21708_a71fc95581_66.get()
                    _roots.operands[-1].append(value_82)
                    value_83 = _storage._copy_37f69ecb266d05(value_82, False)
                    _roots.operands[-1].append(value_83)
                    value_84 = _Cell(value_83)
                    _roots.operands[-1].append(value_84)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_85 = _Cell("")
                            _roots.operands[-1].append(value_85)
                            value_86 = _Cell(4.0)
                            _roots.operands[-1].append(value_86)
                            value_87 = _Cell("(contents, permission, callback, details) => {\n    if (permission !== 'media') { callback(true); return }\n    const allowed = contents === primary() && details.isMainFrame && applicationFrame(details.requestingUrl)\n      && 'mediaTypes' in details && details.mediaTypes.length === 1 && details.mediaTypes[0] === 'audio'\n    if (!allowed) { callback(false); return }\n    if (process.platform !== 'darwin') { callback(true); return }\n    void systemPreferences.askForMediaAccess('microphone').then(callback, () => { callback(false) })\n  }")
                            _roots.operands[-1].append(value_87)
                            value_88 = _Cell(False)
                            _roots.operands[-1].append(value_88)
                            value_89 = _Cell(True)
                            _roots.operands[-1].append(value_89)
                            value_90 = local_t2p_l21702_547e4afc2d_4.get()
                            _roots.operands[-1].append(value_90)
                            value_91 = _storage._copy_37f69ecb266d05(value_90, False)
                            _roots.operands[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _roots.operands[-1].append(value_92)
                            def value_93(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return fn_t2p_main_apps_desktop_src_microphone_per_585dac1749(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_94 = capture0.get()
                                    value_95 = _storage._copy_37f69ecb266d05(value_94, True)
                                    value_96 = _Cell(value_95)
                                    return value_93(value_96)
                                return _Function(fn_t2p_main_apps_desktop_src_microphone_per_585dac1749, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_microphone_per_585dac1749), (state, capture0,))
                            value_97 = _roots.keep(value_93(value_92))
                            value_98 = _Cell(value_97)
                            _roots.operands[-1].append(value_98)
                            value_99 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_85, value_86, value_87, value_88, value_89, value_98)
                            _roots.operands[-1].append(value_99)
                            value_100 = _Cell(value_99)
                            _roots.operands[-1].append(value_100)
                            value_101 = _roots.keep(_Vector([value_100], 1))
                            local_t2p_l21710_9985e7f190_101 = _roots.bind(_Cell(value_101))
                        value_103 = _roots.keep(local_t2p_l21710_9985e7f190_101)
                        value_104 = _roots.keep(value_103)
                    value_105 = _Cell(value_104)
                    _roots.operands[-1].append(value_105)
                    value_106 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_78, value_81, value_84, value_105)
                    _roots.operands[-1].append(value_106)
                    value_107 = _roots.keep(value_106)
            try:
                value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_108)
                return value_108
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_apps_desktop_src_microphone_per_0cf04fd94e(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_microphone_per_0cf04fd94e"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_apps_desktop_src_microphone_per_87e3d3652d(state):
    "Generated function: fn_t2p_main_apps_desktop_src_microphone_per_87e3d3652d"
    with state._heap.frame(state, ()) as _roots:
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l21711_e79ef0795a_1 = _roots.bind(_Cell(value_1))
            finally:
                _roots.heap.poll()
            try:
                value_3 = local_t2p_l21711_e79ef0795a_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_microphone_per_3793d579c2 = False
def fn_t2p_main_apps_desktop_src_microphone_per_3793d579c2(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_microphone_per_3793d579c2"
    global _linked_fn_t2p_main_apps_desktop_src_microphone_per_3793d579c2, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_microphone_per_3793d579c2:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_microphone_per_3793d579c2 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_main_apps_desktop_src_microphone_per_16bb323728.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2525___67993e160d(state, value_2)
            with _roots.heap.statement_context:
                value_4 = state.global_t2p_main_apps_desktop_src_microphone_per_16bb323728.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_94_0f9f9ae2ac(state, value_5)
            with _roots.heap.statement_context:
                value_7 = state.global_t2p_main_apps_desktop_src_microphone_per_16bb323728.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_12817____6ce2d8e4df(state, value_8)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_microphone_per_3bc9cbafb8 = False
def fn_t2p_main_apps_desktop_src_microphone_per_3bc9cbafb8(state):
    "Generated function: fn_t2p_main_apps_desktop_src_microphone_per_3bc9cbafb8"
    global _linked_fn_t2p_main_apps_desktop_src_microphone_per_3bc9cbafb8, unit_5f1acd6a945c
    if not _linked_fn_t2p_main_apps_desktop_src_microphone_per_3bc9cbafb8:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_t2p_main_apps_desktop_src_microphone_per_3bc9cbafb8 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("installMicrophonePermissions")
                _roots.operands[-1].append(value_1)
                value_2 = state.global_t2p_main_apps_desktop_src_microphone_per_16bb323728.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("installMicrophonePermissions_700")
                _roots.operands[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn_t2p_main_apps_desktop_src_microphone_per_003e10ff41(state)
                    def clone():
                        return value_5()
                    return _Function(fn_t2p_main_apps_desktop_src_microphone_per_003e10ff41, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_microphone_per_003e10ff41), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_098c8211d8(state, value_1, value_3, value_4, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _roots.keep(_Vector([value_9], 1))
                local_t2p_l21712_f8573f40d3_10 = _roots.bind(_Cell(value_10))
            try:
                value_12 = local_t2p_l21712_f8573f40d3_10
                _roots.operands[0].append(value_12)
                return value_12
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_apps_desktop_src_microphone_per_3b607247dd(state):
    "Generated function: fn_t2p_main_apps_desktop_src_microphone_per_3b607247dd"
    with state._heap.frame(state, ()) as _roots:
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l21713_f815697856_1 = _roots.bind(_Cell(value_1))
            finally:
                _roots.heap.poll()
            try:
                value_3 = local_t2p_l21713_f815697856_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_microphone_per_428709a457 = False
def fn_t2p_main_apps_desktop_src_microphone_per_428709a457(state, local_t2p_l21714_befa5e012e_0, local_t2p_l21715_b60f8bd0d4_1, local_t2p_l21716_3999912f3e_2, local_t2p_l21717_305d131c60_3):
    "Generated function: fn_t2p_main_apps_desktop_src_microphone_per_428709a457"
    global _linked_fn_t2p_main_apps_desktop_src_microphone_per_428709a457, unit_978244ecfe9e
    if not _linked_fn_t2p_main_apps_desktop_src_microphone_per_428709a457:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_main_apps_desktop_src_microphone_per_428709a457 = True
    with state._heap.frame(state, (local_t2p_l21714_befa5e012e_0, local_t2p_l21715_b60f8bd0d4_1, local_t2p_l21716_3999912f3e_2, local_t2p_l21717_305d131c60_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l21715_b60f8bd0d4_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l21717_305d131c60_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l21714_befa5e012e_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21717_305d131c60_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = fn_t2p_main_apps_desktop_src_microphone_per_3c78df97ea(state, value_7, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_microphone_per_f6d1f130a4 = False
def fn_t2p_main_apps_desktop_src_microphone_per_f6d1f130a4(state, local_t2p_l21718_d575b66c6b_0, local_t2p_l21719_31c62e0fae_1, local_t2p_l21720_11d18c1c3d_2, local_t2p_l21721_4cbc0276ad_3, local_t2p_l21722_f3a4bcc486_4, local_t2p_l21723_99ff9d7419_5, local_t2p_l21724_ef20b39aca_6, local_t2p_l21725_de1c0073a5_7):
    "Generated function: fn_t2p_main_apps_desktop_src_microphone_per_f6d1f130a4"
    global _linked_fn_t2p_main_apps_desktop_src_microphone_per_f6d1f130a4, unit_232313f05355, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_edcfcb5b6843, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_main_apps_desktop_src_microphone_per_f6d1f130a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_main_apps_desktop_src_microphone_per_f6d1f130a4 = True
    with state._heap.frame(state, (local_t2p_l21718_d575b66c6b_0, local_t2p_l21719_31c62e0fae_1, local_t2p_l21720_11d18c1c3d_2, local_t2p_l21721_4cbc0276ad_3, local_t2p_l21722_f3a4bcc486_4, local_t2p_l21723_99ff9d7419_5, local_t2p_l21724_ef20b39aca_6, local_t2p_l21725_de1c0073a5_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l21723_99ff9d7419_5.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = "media"
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_12,))
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_11, value_14)
                value_16 = _roots.keep(not (value_15))
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_17,))
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_19)
                if value_20:
                    try:
                        value_21 = True
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_21,))
                        _roots.operands[0].append(value_22)
                        return value_22
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_23():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_24 = local_t2p_l21722_f3a4bcc486_4.get()
                                                            _roots.operands[-1].append(value_24)
                                                            value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                                                            _roots.operands[-1].append(value_25)
                                                            value_26 = _Cell(value_25)
                                                            _roots.operands[-1].append(value_26)
                                                            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                                                            _roots.operands[-1].append(value_27)
                                                            value_28 = _Cell(value_27)
                                                            _roots.operands[-1].append(value_28)
                                                            value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsLooseEqual_90196____81f8c70472(state, value_26, value_28)
                                                            value_30 = _roots.keep(not (value_29))
                                                            value_31 = value_30
                                                            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_31,))
                                                            _roots.operands[-1].append(value_32)
                                                            local_t2p_l21726_2ed553edae_32 = _roots.bind(_Cell(value_32))
                                                        value_34 = local_t2p_l21726_2ed553edae_32.get()
                                                        _roots.operands[-1].append(value_34)
                                                        value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                                                        _roots.operands[-1].append(value_35)
                                                        value_36 = _Cell(value_35)
                                                        _roots.operands[-1].append(value_36)
                                                        value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_36)
                                                        if value_37:
                                                            value_39 = local_t2p_l21722_f3a4bcc486_4.get()
                                                            _roots.operands[-1].append(value_39)
                                                            value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                                                            _roots.operands[-1].append(value_40)
                                                            value_41 = _Cell(value_40)
                                                            _roots.operands[-1].append(value_41)
                                                            value_42 = local_t2p_l21718_d575b66c6b_0.get()
                                                            _roots.operands[-1].append(value_42)
                                                            value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                                                            _roots.operands[-1].append(value_43)
                                                            value_44 = _Cell(value_43)
                                                            _roots.operands[-1].append(value_44)
                                                            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                                            _roots.operands[-1].append(value_45)
                                                            value_46 = _Cell(value_45)
                                                            _roots.operands[-1].append(value_46)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_47 = _Vector([], 0)
                                                                    local_t2p_l21727_93cf122538_47 = _roots.bind(_Cell(value_47))
                                                                finally:
                                                                    _roots.heap.poll()
                                                                value_49 = _roots.keep(local_t2p_l21727_93cf122538_47)
                                                                value_50 = _roots.keep(value_49)
                                                            value_51 = _Cell(value_50)
                                                            _roots.operands[-1].append(value_51)
                                                            value_52 = _Cell("primary")
                                                            _roots.operands[-1].append(value_52)
                                                            value_53 = _Cell(True)
                                                            _roots.operands[-1].append(value_53)
                                                            value_54 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_44, value_46, value_51, value_52, value_53)
                                                            _roots.operands[-1].append(value_54)
                                                            value_55 = _Cell(value_54)
                                                            _roots.operands[-1].append(value_55)
                                                            value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_41, value_55)
                                                            value_57 = value_56
                                                            value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_57,))
                                                            _roots.operands[-1].append(value_58)
                                                            value_38 = value_58
                                                        else:
                                                            value_59 = local_t2p_l21726_2ed553edae_32.get()
                                                            _roots.operands[-1].append(value_59)
                                                            value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                                                            _roots.operands[-1].append(value_60)
                                                            value_38 = value_60
                                                        value_61 = _roots.keep(value_38)
                                                    local_t2p_l21728_418819b781_61 = _roots.bind(_Cell(value_61))
                                                value_63 = local_t2p_l21728_418819b781_61.get()
                                                _roots.operands[-1].append(value_63)
                                                value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                                                _roots.operands[-1].append(value_64)
                                                value_65 = _Cell(value_64)
                                                _roots.operands[-1].append(value_65)
                                                value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_65)
                                                if value_66:
                                                    value_68 = local_t2p_l21725_de1c0073a5_7.get()
                                                    _roots.operands[-1].append(value_68)
                                                    value_69 = _storage._copy_37f69ecb266d05(value_68, False)
                                                    _roots.operands[-1].append(value_69)
                                                    value_70 = _Cell(value_69)
                                                    _roots.operands[-1].append(value_70)
                                                    value_71 = _Cell("isMainFrame")
                                                    _roots.operands[-1].append(value_71)
                                                    value_72 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_70, value_71)
                                                    _roots.operands[-1].append(value_72)
                                                    value_67 = value_72
                                                else:
                                                    value_73 = local_t2p_l21728_418819b781_61.get()
                                                    _roots.operands[-1].append(value_73)
                                                    value_74 = _storage._copy_37f69ecb266d05(value_73, False)
                                                    _roots.operands[-1].append(value_74)
                                                    value_67 = value_74
                                                value_75 = _roots.keep(value_67)
                                            return value_75
                                        value_76 = _roots.keep(value_23())
                                        local_t2p_l21729_b272f21f88_76 = _roots.bind(_Cell(value_76))
                                    value_78 = local_t2p_l21729_b272f21f88_76.get()
                                    _roots.operands[-1].append(value_78)
                                    value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                                    _roots.operands[-1].append(value_79)
                                    value_80 = _Cell(value_79)
                                    _roots.operands[-1].append(value_80)
                                    value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_80)
                                    if value_81:
                                        value_83 = _Cell("t2p_main_apps_desktop_src_microphone_permissions_ts:179")
                                        _roots.operands[-1].append(value_83)
                                        value_84 = _Cell("applicationFrame")
                                        _roots.operands[-1].append(value_84)
                                        value_85 = _Cell(1.0)
                                        _roots.operands[-1].append(value_85)
                                        value_86 = _Cell("")
                                        _roots.operands[-1].append(value_86)
                                        value_87 = _Cell(True)
                                        _roots.operands[-1].append(value_87)
                                        value_88 = _Cell(True)
                                        _roots.operands[-1].append(value_88)
                                        def value_89():
                                            def invoke(argument0, argument1, argument2, argument3):
                                                return fn_t2p_main_apps_desktop_src_microphone_per_428709a457(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                return value_89()
                                            return _Function(fn_t2p_main_apps_desktop_src_microphone_per_428709a457, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_microphone_per_428709a457), (state, ))
                                        value_90 = _roots.keep(value_89())
                                        value_91 = _Cell(value_90)
                                        _roots.operands[-1].append(value_91)
                                        value_92 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_83, value_84, value_85, value_86, value_87, value_88, value_91)
                                        _roots.operands[-1].append(value_92)
                                        value_93 = _Cell(value_92)
                                        _roots.operands[-1].append(value_93)
                                        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        _roots.operands[-1].append(value_94)
                                        value_95 = _Cell(value_94)
                                        _roots.operands[-1].append(value_95)
                                        def value_96():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_97 = local_t2p_l21724_ef20b39aca_6.get()
                                                    value_98 = _storage._copy_37f69ecb266d05(value_97, False)
                                                    value_99 = _Cell(value_98)
                                                    value_100 = _Vector([value_99], 1)
                                                    local_t2p_l21730_50f2cdc019_100 = _roots.bind(_Cell(value_100))
                                                finally:
                                                    _roots.heap.poll()
                                                value_102 = _roots.keep(local_t2p_l21730_50f2cdc019_100)
                                                value_103 = _roots.keep(value_102)
                                            return value_103
                                        value_104 = _roots.keep(value_96())
                                        value_105 = _Cell(value_104)
                                        _roots.operands[-1].append(value_105)
                                        value_106 = _Cell("applicationFrame")
                                        _roots.operands[-1].append(value_106)
                                        value_107 = _Cell(True)
                                        _roots.operands[-1].append(value_107)
                                        value_108 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_93, value_95, value_105, value_106, value_107)
                                        _roots.operands[-1].append(value_108)
                                        value_82 = value_108
                                    else:
                                        value_109 = local_t2p_l21729_b272f21f88_76.get()
                                        _roots.operands[-1].append(value_109)
                                        value_110 = _storage._copy_37f69ecb266d05(value_109, False)
                                        _roots.operands[-1].append(value_110)
                                        value_82 = value_110
                                    value_111 = _roots.keep(value_82)
                                local_t2p_l21731_5aa43c3d78_111 = _roots.bind(_Cell(value_111))
                            value_113 = local_t2p_l21731_5aa43c3d78_111.get()
                            _roots.operands[-1].append(value_113)
                            value_114 = _storage._copy_37f69ecb266d05(value_113, False)
                            _roots.operands[-1].append(value_114)
                            value_115 = _Cell(value_114)
                            _roots.operands[-1].append(value_115)
                            value_116 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_115)
                            if value_116:
                                value_118 = local_t2p_l21725_de1c0073a5_7.get()
                                _roots.operands[-1].append(value_118)
                                value_119 = _storage._copy_37f69ecb266d05(value_118, False)
                                _roots.operands[-1].append(value_119)
                                value_120 = _Cell(value_119)
                                _roots.operands[-1].append(value_120)
                                value_121 = _Cell("mediaType")
                                _roots.operands[-1].append(value_121)
                                value_122 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_120, value_121)
                                _roots.operands[-1].append(value_122)
                                value_123 = _Cell(value_122)
                                _roots.operands[-1].append(value_123)
                                value_124 = "audio"
                                value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_124,))
                                _roots.operands[-1].append(value_125)
                                value_126 = _Cell(value_125)
                                _roots.operands[-1].append(value_126)
                                value_127 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_123, value_126)
                                value_128 = value_127
                                value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_128,))
                                _roots.operands[-1].append(value_129)
                                value_117 = value_129
                            else:
                                value_130 = local_t2p_l21731_5aa43c3d78_111.get()
                                _roots.operands[-1].append(value_130)
                                value_131 = _storage._copy_37f69ecb266d05(value_130, False)
                                _roots.operands[-1].append(value_131)
                                value_117 = value_131
                            value_132 = _roots.keep(value_117)
                        local_t2p_l21732_6820796926_132 = _roots.bind(_Cell(value_132))
                    value_134 = local_t2p_l21732_6820796926_132.get()
                    _roots.operands[-1].append(value_134)
                    value_135 = _storage._copy_37f69ecb266d05(value_134, False)
                    _roots.operands[-1].append(value_135)
                    value_136 = _Cell(value_135)
                    _roots.operands[-1].append(value_136)
                    value_137 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_136)
                    if value_137:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_139 = _Cell("process")
                                _roots.operands[-1].append(value_139)
                                value_140 = _Cell(True)
                                _roots.operands[-1].append(value_140)
                                value_141 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_139, value_140)
                                _roots.operands[-1].append(value_141)
                                value_142 = _Cell(value_141)
                                _roots.operands[-1].append(value_142)
                                value_143 = _Cell("platform")
                                _roots.operands[-1].append(value_143)
                                value_144 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_142, value_143)
                                _roots.operands[-1].append(value_144)
                                value_145 = _Cell(value_144)
                                _roots.operands[-1].append(value_145)
                                value_146 = "darwin"
                                value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_146,))
                                _roots.operands[-1].append(value_147)
                                value_148 = _Cell(value_147)
                                _roots.operands[-1].append(value_148)
                                value_149 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_145, value_148)
                                value_150 = _roots.keep(not (value_149))
                                value_151 = value_150
                                value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_151,))
                                _roots.operands[-1].append(value_152)
                                local_t2p_l21733_9ebd29b6aa_152 = _roots.bind(_Cell(value_152))
                            value_154 = local_t2p_l21733_9ebd29b6aa_152.get()
                            _roots.operands[-1].append(value_154)
                            value_155 = _storage._copy_37f69ecb266d05(value_154, False)
                            _roots.operands[-1].append(value_155)
                            value_156 = _Cell(value_155)
                            _roots.operands[-1].append(value_156)
                            value_157 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_156)
                            if value_157:
                                value_159 = local_t2p_l21733_9ebd29b6aa_152.get()
                                _roots.operands[-1].append(value_159)
                                value_160 = _storage._copy_37f69ecb266d05(value_159, False)
                                _roots.operands[-1].append(value_160)
                                value_158 = value_160
                            else:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_161 = _Cell("systemPreferences")
                                        _roots.operands[-1].append(value_161)
                                        value_162 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainBi_7365ae9a2d(state, value_161)
                                        _roots.operands[-1].append(value_162)
                                        local_t2p_l21734_6a25dd3fa0_162 = _roots.bind(_Cell(value_162))
                                    with _roots.heap.statement_context:
                                        value_164 = local_t2p_l21734_6a25dd3fa0_162.get()
                                        _roots.operands[-1].append(value_164)
                                        value_165 = _storage._copy_37f69ecb266d05(value_164, False)
                                        _roots.operands[-1].append(value_165)
                                        value_166 = _Cell(value_165)
                                        _roots.operands[-1].append(value_166)
                                        value_167 = "getMediaAccessStatus"
                                        value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_167,))
                                        _roots.operands[-1].append(value_168)
                                        value_169 = _Cell(value_168)
                                        _roots.operands[-1].append(value_169)
                                        value_170 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_166, value_169)
                                        _roots.operands[-1].append(value_170)
                                        local_t2p_l21735_31d1738bc3_170 = _roots.bind(_Cell(value_170))
                                    with _roots.heap.statement_context:
                                        value_172 = local_t2p_l21734_6a25dd3fa0_162.get()
                                        _roots.operands[-1].append(value_172)
                                        value_173 = _storage._copy_37f69ecb266d05(value_172, False)
                                        _roots.operands[-1].append(value_173)
                                        value_174 = _Cell(value_173)
                                        _roots.operands[-1].append(value_174)
                                        value_175 = local_t2p_l21735_31d1738bc3_170.get()
                                        _roots.operands[-1].append(value_175)
                                        value_176 = _storage._copy_37f69ecb266d05(value_175, False)
                                        _roots.operands[-1].append(value_176)
                                        value_177 = _Cell(value_176)
                                        _roots.operands[-1].append(value_177)
                                        value_178 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_174, value_177)
                                        _roots.operands[-1].append(value_178)
                                        local_t2p_l21736_8491d99946_178 = _roots.bind(_Cell(value_178))
                                    value_180 = local_t2p_l21736_8491d99946_178.get()
                                    _roots.operands[-1].append(value_180)
                                    value_181 = _storage._copy_37f69ecb266d05(value_180, False)
                                    _roots.operands[-1].append(value_181)
                                    value_182 = _Cell(value_181)
                                    _roots.operands[-1].append(value_182)
                                    value_183 = local_t2p_l21734_6a25dd3fa0_162.get()
                                    _roots.operands[-1].append(value_183)
                                    value_184 = _storage._copy_37f69ecb266d05(value_183, False)
                                    _roots.operands[-1].append(value_184)
                                    value_185 = _Cell(value_184)
                                    _roots.operands[-1].append(value_185)
                                    value_186 = local_t2p_l21735_31d1738bc3_170.get()
                                    _roots.operands[-1].append(value_186)
                                    value_187 = _storage._copy_37f69ecb266d05(value_186, False)
                                    _roots.operands[-1].append(value_187)
                                    value_188 = _Cell(value_187)
                                    _roots.operands[-1].append(value_188)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_189 = "microphone"
                                            value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_189,))
                                            value_191 = _Cell(value_190)
                                            value_192 = _Vector([value_191], 1)
                                            local_t2p_l21737_9ede316f62_192 = _roots.bind(_Cell(value_192))
                                        finally:
                                            _roots.heap.poll()
                                        value_194 = _roots.keep(local_t2p_l21737_9ede316f62_192)
                                        value_195 = _roots.keep(value_194)
                                    value_196 = _Cell(value_195)
                                    _roots.operands[-1].append(value_196)
                                    value_197 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_182, value_185, value_188, value_196)
                                    _roots.operands[-1].append(value_197)
                                    value_198 = _roots.keep(value_197)
                                value_199 = _Cell(value_198)
                                _roots.operands[-1].append(value_199)
                                value_200 = "granted"
                                value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_200,))
                                _roots.operands[-1].append(value_201)
                                value_202 = _Cell(value_201)
                                _roots.operands[-1].append(value_202)
                                value_203 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_199, value_202)
                                value_204 = value_203
                                value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_204,))
                                _roots.operands[-1].append(value_205)
                                value_158 = value_205
                            value_206 = _roots.keep(value_158)
                        value_138 = value_206
                    else:
                        value_207 = local_t2p_l21732_6820796926_132.get()
                        _roots.operands[-1].append(value_207)
                        value_208 = _storage._copy_37f69ecb266d05(value_207, False)
                        _roots.operands[-1].append(value_208)
                        value_138 = value_208
                    value_209 = _roots.keep(value_138)
                _roots.operands[0].append(value_209)
                return value_209
            try:
                value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_210)
                return value_210
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_microphone_per_e7fbe4756c = False
def fn_t2p_main_apps_desktop_src_microphone_per_e7fbe4756c(state, local_t2p_l21738_f958bc9458_0, local_t2p_l21739_689d05e2c2_1, local_t2p_l21740_1cf6cf6dcd_2, local_t2p_l21741_35e63cdc58_3, local_t2p_l21742_3459ad0c43_4):
    "Generated function: fn_t2p_main_apps_desktop_src_microphone_per_e7fbe4756c"
    global _linked_fn_t2p_main_apps_desktop_src_microphone_per_e7fbe4756c, unit_978244ecfe9e
    if not _linked_fn_t2p_main_apps_desktop_src_microphone_per_e7fbe4756c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_main_apps_desktop_src_microphone_per_e7fbe4756c = True
    with state._heap.frame(state, (local_t2p_l21738_f958bc9458_0, local_t2p_l21739_689d05e2c2_1, local_t2p_l21740_1cf6cf6dcd_2, local_t2p_l21741_35e63cdc58_3, local_t2p_l21742_3459ad0c43_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l21738_f958bc9458_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l21742_3459ad0c43_4.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l21739_689d05e2c2_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l21740_1cf6cf6dcd_2.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l21742_3459ad0c43_4.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(0.0)
                _roots.operands[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_18, value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l21742_3459ad0c43_4.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(1.0)
                _roots.operands[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_23, value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l21742_3459ad0c43_4.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(2.0)
                _roots.operands[-1].append(value_29)
                value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_28, value_29)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l21742_3459ad0c43_4.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(3.0)
                _roots.operands[-1].append(value_34)
                value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_33, value_34)
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = fn_t2p_main_apps_desktop_src_microphone_per_f6d1f130a4(state, value_8, value_10, value_13, value_16, value_21, value_26, value_31, value_36)
                _roots.operands[-1].append(value_37)
                _roots.operands[0].append(value_37)
                return value_37
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_microphone_per_d85e3697c2 = False
def fn_t2p_main_apps_desktop_src_microphone_per_d85e3697c2(state, local_t2p_l21743_fbfcc3e522_0, local_t2p_l21744_27eef2046f_1, local_t2p_l21745_988b448313_2, local_t2p_l21746_00f31da6ce_3):
    "Generated function: fn_t2p_main_apps_desktop_src_microphone_per_d85e3697c2"
    global _linked_fn_t2p_main_apps_desktop_src_microphone_per_d85e3697c2, unit_8bbb157562b1, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_microphone_per_d85e3697c2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_microphone_per_d85e3697c2 = True
    with state._heap.frame(state, (local_t2p_l21743_fbfcc3e522_0, local_t2p_l21744_27eef2046f_1, local_t2p_l21745_988b448313_2, local_t2p_l21746_00f31da6ce_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l21743_fbfcc3e522_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = False
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_10,))
                        value_12 = _Cell(value_11)
                        value_13 = _Vector([value_12], 1)
                        local_t2p_l21747_bd9c828f2e_13 = _roots.bind(_Cell(value_13))
                    finally:
                        _roots.heap.poll()
                    value_15 = _roots.keep(local_t2p_l21747_bd9c828f2e_13)
                    value_16 = _roots.keep(value_15)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell("callback")
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(True)
                _roots.operands[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_7, value_9, value_17, value_18, value_19)
                _roots.operands[-1].append(value_20)
            try:
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_21)
                return value_21
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_apps_desktop_src_microphone_per_9c0552e1d3(state, local_t2p_l21748_ee181acbc2_0, local_t2p_l21749_bcdbcffc7d_1, local_t2p_l21750_95d93a4420_2, local_t2p_l21751_13cdb72556_3, local_t2p_l21752_ef54a114e4_4):
    "Generated function: fn_t2p_main_apps_desktop_src_microphone_per_9c0552e1d3"
    with state._heap.frame(state, (local_t2p_l21748_ee181acbc2_0, local_t2p_l21749_bcdbcffc7d_1, local_t2p_l21750_95d93a4420_2, local_t2p_l21751_13cdb72556_3, local_t2p_l21752_ef54a114e4_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l21748_ee181acbc2_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l21752_ef54a114e4_4.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l21749_bcdbcffc7d_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l21750_95d93a4420_2.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = fn_t2p_main_apps_desktop_src_microphone_per_d85e3697c2(state, value_8, value_10, value_13, value_16)
                _roots.operands[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_microphone_per_3ef8d8f9ae = False
def fn_t2p_main_apps_desktop_src_microphone_per_3ef8d8f9ae(state, local_t2p_l21753_b3228d208f_0, local_t2p_l21754_daa6a65968_1, local_t2p_l21755_c42ecd3a6d_2, local_t2p_l21756_6377efdec1_3, local_t2p_l21757_ffd7511945_4, local_t2p_l21758_24ec6b073b_5, local_t2p_l21759_88a3fa3b0a_6, local_t2p_l21760_416b5bbfe0_7):
    "Generated function: fn_t2p_main_apps_desktop_src_microphone_per_3ef8d8f9ae"
    global _linked_fn_t2p_main_apps_desktop_src_microphone_per_3ef8d8f9ae, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_edcfcb5b6843, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_microphone_per_3ef8d8f9ae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_microphone_per_3ef8d8f9ae = True
    with state._heap.frame(state, (local_t2p_l21753_b3228d208f_0, local_t2p_l21754_daa6a65968_1, local_t2p_l21755_c42ecd3a6d_2, local_t2p_l21756_6377efdec1_3, local_t2p_l21757_ffd7511945_4, local_t2p_l21758_24ec6b073b_5, local_t2p_l21759_88a3fa3b0a_6, local_t2p_l21760_416b5bbfe0_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = _Cell("allowed")
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(False)
                _roots.operands[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_9, value_10)
                _roots.operands[-1].append(value_11)
                local_t2p_l21761_0b0faf33f3_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                value_13 = local_t2p_l21758_24ec6b073b_5.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = "media"
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_16,))
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_15, value_18)
                value_20 = _roots.keep(not (value_19))
                value_21 = value_20
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_21,))
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_23)
                if value_24:
                    with _roots.heap.statement_context:
                        value_25 = local_t2p_l21759_88a3fa3b0a_6.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        with _roots.heap.scope_context:
                            try:
                                value_30 = True
                                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_30,))
                                value_32 = _Cell(value_31)
                                value_33 = _Vector([value_32], 1)
                                local_t2p_l21762_8b97c473e0_33 = _roots.bind(_Cell(value_33))
                            finally:
                                _roots.heap.poll()
                            value_35 = _roots.keep(local_t2p_l21762_8b97c473e0_33)
                            value_36 = _roots.keep(value_35)
                        value_37 = _Cell(value_36)
                        _roots.operands[-1].append(value_37)
                        value_38 = _Cell("callback")
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell(True)
                        _roots.operands[-1].append(value_39)
                        value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_27, value_29, value_37, value_38, value_39)
                        _roots.operands[-1].append(value_40)
                    try:
                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[0].append(value_41)
                        return value_41
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_42 = local_t2p_l21761_0b0faf33f3_11.get()
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_44():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_45 = local_t2p_l21757_ffd7511945_4.get()
                                                            _roots.operands[-1].append(value_45)
                                                            value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                                                            _roots.operands[-1].append(value_46)
                                                            value_47 = _Cell(value_46)
                                                            _roots.operands[-1].append(value_47)
                                                            value_48 = local_t2p_l21753_b3228d208f_0.get()
                                                            _roots.operands[-1].append(value_48)
                                                            value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                                                            _roots.operands[-1].append(value_49)
                                                            value_50 = _Cell(value_49)
                                                            _roots.operands[-1].append(value_50)
                                                            value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                                            _roots.operands[-1].append(value_51)
                                                            value_52 = _Cell(value_51)
                                                            _roots.operands[-1].append(value_52)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_53 = _Vector([], 0)
                                                                    local_t2p_l21763_e28c66c831_53 = _roots.bind(_Cell(value_53))
                                                                finally:
                                                                    _roots.heap.poll()
                                                                value_55 = _roots.keep(local_t2p_l21763_e28c66c831_53)
                                                                value_56 = _roots.keep(value_55)
                                                            value_57 = _Cell(value_56)
                                                            _roots.operands[-1].append(value_57)
                                                            value_58 = _Cell("primary")
                                                            _roots.operands[-1].append(value_58)
                                                            value_59 = _Cell(True)
                                                            _roots.operands[-1].append(value_59)
                                                            value_60 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_50, value_52, value_57, value_58, value_59)
                                                            _roots.operands[-1].append(value_60)
                                                            value_61 = _Cell(value_60)
                                                            _roots.operands[-1].append(value_61)
                                                            value_62 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_47, value_61)
                                                            value_63 = value_62
                                                            value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_63,))
                                                            _roots.operands[-1].append(value_64)
                                                            local_t2p_l21764_4c12d4b475_64 = _roots.bind(_Cell(value_64))
                                                        value_66 = local_t2p_l21764_4c12d4b475_64.get()
                                                        _roots.operands[-1].append(value_66)
                                                        value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                                                        _roots.operands[-1].append(value_67)
                                                        value_68 = _Cell(value_67)
                                                        _roots.operands[-1].append(value_68)
                                                        value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_68)
                                                        if value_69:
                                                            value_71 = local_t2p_l21760_416b5bbfe0_7.get()
                                                            _roots.operands[-1].append(value_71)
                                                            value_72 = _storage._copy_37f69ecb266d05(value_71, False)
                                                            _roots.operands[-1].append(value_72)
                                                            value_73 = _Cell(value_72)
                                                            _roots.operands[-1].append(value_73)
                                                            value_74 = _Cell("isMainFrame")
                                                            _roots.operands[-1].append(value_74)
                                                            value_75 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_73, value_74)
                                                            _roots.operands[-1].append(value_75)
                                                            value_70 = value_75
                                                        else:
                                                            value_76 = local_t2p_l21764_4c12d4b475_64.get()
                                                            _roots.operands[-1].append(value_76)
                                                            value_77 = _storage._copy_37f69ecb266d05(value_76, False)
                                                            _roots.operands[-1].append(value_77)
                                                            value_70 = value_77
                                                        value_78 = _roots.keep(value_70)
                                                    local_t2p_l21765_0fb0bd8c41_78 = _roots.bind(_Cell(value_78))
                                                value_80 = local_t2p_l21765_0fb0bd8c41_78.get()
                                                _roots.operands[-1].append(value_80)
                                                value_81 = _storage._copy_37f69ecb266d05(value_80, False)
                                                _roots.operands[-1].append(value_81)
                                                value_82 = _Cell(value_81)
                                                _roots.operands[-1].append(value_82)
                                                value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_82)
                                                if value_83:
                                                    value_85 = _Cell("t2p_main_apps_desktop_src_microphone_permissions_ts:179")
                                                    _roots.operands[-1].append(value_85)
                                                    value_86 = _Cell("applicationFrame")
                                                    _roots.operands[-1].append(value_86)
                                                    value_87 = _Cell(1.0)
                                                    _roots.operands[-1].append(value_87)
                                                    value_88 = _Cell("")
                                                    _roots.operands[-1].append(value_88)
                                                    value_89 = _Cell(True)
                                                    _roots.operands[-1].append(value_89)
                                                    value_90 = _Cell(True)
                                                    _roots.operands[-1].append(value_90)
                                                    def value_91():
                                                        def invoke(argument0, argument1, argument2, argument3):
                                                            return fn_t2p_main_apps_desktop_src_microphone_per_428709a457(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                        def clone():
                                                            return value_91()
                                                        return _Function(fn_t2p_main_apps_desktop_src_microphone_per_428709a457, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_microphone_per_428709a457), (state, ))
                                                    value_92 = _roots.keep(value_91())
                                                    value_93 = _Cell(value_92)
                                                    _roots.operands[-1].append(value_93)
                                                    value_94 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_85, value_86, value_87, value_88, value_89, value_90, value_93)
                                                    _roots.operands[-1].append(value_94)
                                                    value_95 = _Cell(value_94)
                                                    _roots.operands[-1].append(value_95)
                                                    value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                                    _roots.operands[-1].append(value_96)
                                                    value_97 = _Cell(value_96)
                                                    _roots.operands[-1].append(value_97)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_98 = local_t2p_l21760_416b5bbfe0_7.get()
                                                            _roots.operands[-1].append(value_98)
                                                            value_99 = _storage._copy_37f69ecb266d05(value_98, False)
                                                            _roots.operands[-1].append(value_99)
                                                            value_100 = _Cell(value_99)
                                                            _roots.operands[-1].append(value_100)
                                                            value_101 = _Cell("requestingUrl")
                                                            _roots.operands[-1].append(value_101)
                                                            value_102 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_100, value_101)
                                                            _roots.operands[-1].append(value_102)
                                                            value_103 = _Cell(value_102)
                                                            _roots.operands[-1].append(value_103)
                                                            value_104 = _roots.keep(_Vector([value_103], 1))
                                                            local_t2p_l21766_76006ce8db_104 = _roots.bind(_Cell(value_104))
                                                        value_106 = _roots.keep(local_t2p_l21766_76006ce8db_104)
                                                        value_107 = _roots.keep(value_106)
                                                    value_108 = _Cell(value_107)
                                                    _roots.operands[-1].append(value_108)
                                                    value_109 = _Cell("applicationFrame")
                                                    _roots.operands[-1].append(value_109)
                                                    value_110 = _Cell(True)
                                                    _roots.operands[-1].append(value_110)
                                                    value_111 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_95, value_97, value_108, value_109, value_110)
                                                    _roots.operands[-1].append(value_111)
                                                    value_84 = value_111
                                                else:
                                                    value_112 = local_t2p_l21765_0fb0bd8c41_78.get()
                                                    _roots.operands[-1].append(value_112)
                                                    value_113 = _storage._copy_37f69ecb266d05(value_112, False)
                                                    _roots.operands[-1].append(value_113)
                                                    value_84 = value_113
                                                value_114 = _roots.keep(value_84)
                                            return value_114
                                        value_115 = _roots.keep(value_44())
                                        local_t2p_l21767_6dcd75f1c0_115 = _roots.bind(_Cell(value_115))
                                    value_117 = local_t2p_l21767_6dcd75f1c0_115.get()
                                    _roots.operands[-1].append(value_117)
                                    value_118 = _storage._copy_37f69ecb266d05(value_117, False)
                                    _roots.operands[-1].append(value_118)
                                    value_119 = _Cell(value_118)
                                    _roots.operands[-1].append(value_119)
                                    value_120 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_119)
                                    if value_120:
                                        value_122 = local_t2p_l21760_416b5bbfe0_7.get()
                                        _roots.operands[-1].append(value_122)
                                        value_123 = _storage._copy_37f69ecb266d05(value_122, False)
                                        _roots.operands[-1].append(value_123)
                                        value_124 = _Cell(value_123)
                                        _roots.operands[-1].append(value_124)
                                        value_125 = "mediaTypes"
                                        value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_125,))
                                        _roots.operands[-1].append(value_126)
                                        value_127 = _Cell(value_126)
                                        _roots.operands[-1].append(value_127)
                                        value_128 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_283878____4634924c8b(state, value_124, value_127)
                                        value_129 = value_128
                                        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_129,))
                                        _roots.operands[-1].append(value_130)
                                        value_121 = value_130
                                    else:
                                        value_131 = local_t2p_l21767_6dcd75f1c0_115.get()
                                        _roots.operands[-1].append(value_131)
                                        value_132 = _storage._copy_37f69ecb266d05(value_131, False)
                                        _roots.operands[-1].append(value_132)
                                        value_121 = value_132
                                    value_133 = _roots.keep(value_121)
                                local_t2p_l21768_e1e7227469_133 = _roots.bind(_Cell(value_133))
                            value_135 = local_t2p_l21768_e1e7227469_133.get()
                            _roots.operands[-1].append(value_135)
                            value_136 = _storage._copy_37f69ecb266d05(value_135, False)
                            _roots.operands[-1].append(value_136)
                            value_137 = _Cell(value_136)
                            _roots.operands[-1].append(value_137)
                            value_138 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_137)
                            if value_138:
                                value_140 = local_t2p_l21760_416b5bbfe0_7.get()
                                _roots.operands[-1].append(value_140)
                                value_141 = _storage._copy_37f69ecb266d05(value_140, False)
                                _roots.operands[-1].append(value_141)
                                value_142 = _Cell(value_141)
                                _roots.operands[-1].append(value_142)
                                value_143 = _Cell("mediaTypes")
                                _roots.operands[-1].append(value_143)
                                value_144 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_142, value_143)
                                _roots.operands[-1].append(value_144)
                                value_145 = _Cell(value_144)
                                _roots.operands[-1].append(value_145)
                                value_146 = _Cell("length")
                                _roots.operands[-1].append(value_146)
                                value_147 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_145, value_146)
                                _roots.operands[-1].append(value_147)
                                value_148 = _Cell(value_147)
                                _roots.operands[-1].append(value_148)
                                value_149 = 1.0
                                value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_149,))
                                _roots.operands[-1].append(value_150)
                                value_151 = _Cell(value_150)
                                _roots.operands[-1].append(value_151)
                                value_152 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_148, value_151)
                                value_153 = value_152
                                value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_153,))
                                _roots.operands[-1].append(value_154)
                                value_139 = value_154
                            else:
                                value_155 = local_t2p_l21768_e1e7227469_133.get()
                                _roots.operands[-1].append(value_155)
                                value_156 = _storage._copy_37f69ecb266d05(value_155, False)
                                _roots.operands[-1].append(value_156)
                                value_139 = value_156
                            value_157 = _roots.keep(value_139)
                        local_t2p_l21769_59b590a525_157 = _roots.bind(_Cell(value_157))
                    value_159 = local_t2p_l21769_59b590a525_157.get()
                    _roots.operands[-1].append(value_159)
                    value_160 = _storage._copy_37f69ecb266d05(value_159, False)
                    _roots.operands[-1].append(value_160)
                    value_161 = _Cell(value_160)
                    _roots.operands[-1].append(value_161)
                    value_162 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_161)
                    if value_162:
                        value_164 = local_t2p_l21760_416b5bbfe0_7.get()
                        _roots.operands[-1].append(value_164)
                        value_165 = _storage._copy_37f69ecb266d05(value_164, False)
                        _roots.operands[-1].append(value_165)
                        value_166 = _Cell(value_165)
                        _roots.operands[-1].append(value_166)
                        value_167 = _Cell("mediaTypes")
                        _roots.operands[-1].append(value_167)
                        value_168 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_166, value_167)
                        _roots.operands[-1].append(value_168)
                        value_169 = _Cell(value_168)
                        _roots.operands[-1].append(value_169)
                        value_170 = 0.0
                        value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_170,))
                        _roots.operands[-1].append(value_171)
                        value_172 = _Cell(value_171)
                        _roots.operands[-1].append(value_172)
                        value_173 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_169, value_172)
                        _roots.operands[-1].append(value_173)
                        value_174 = _Cell(value_173)
                        _roots.operands[-1].append(value_174)
                        value_175 = "audio"
                        value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_175,))
                        _roots.operands[-1].append(value_176)
                        value_177 = _Cell(value_176)
                        _roots.operands[-1].append(value_177)
                        value_178 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_174, value_177)
                        value_179 = value_178
                        value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_179,))
                        _roots.operands[-1].append(value_180)
                        value_163 = value_180
                    else:
                        value_181 = local_t2p_l21769_59b590a525_157.get()
                        _roots.operands[-1].append(value_181)
                        value_182 = _storage._copy_37f69ecb266d05(value_181, False)
                        _roots.operands[-1].append(value_182)
                        value_163 = value_182
                    value_183 = _roots.keep(value_163)
                value_184 = _Cell(value_183)
                _roots.operands[-1].append(value_184)
                value_185 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_43, value_184)
            with _roots.heap.statement_context:
                value_186 = local_t2p_l21761_0b0faf33f3_11.get()
                _roots.operands[-1].append(value_186)
                value_187 = _Cell(value_186)
                _roots.operands[-1].append(value_187)
                value_188 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_187)
                _roots.operands[-1].append(value_188)
                value_189 = _Cell(value_188)
                _roots.operands[-1].append(value_189)
                value_190 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_189)
                value_191 = _roots.keep(not (value_190))
                value_192 = value_191
                value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_192,))
                _roots.operands[-1].append(value_193)
                value_194 = _Cell(value_193)
                _roots.operands[-1].append(value_194)
                value_195 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_194)
                if value_195:
                    with _roots.heap.statement_context:
                        value_196 = local_t2p_l21759_88a3fa3b0a_6.get()
                        _roots.operands[-1].append(value_196)
                        value_197 = _storage._copy_37f69ecb266d05(value_196, False)
                        _roots.operands[-1].append(value_197)
                        value_198 = _Cell(value_197)
                        _roots.operands[-1].append(value_198)
                        value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_199)
                        value_200 = _Cell(value_199)
                        _roots.operands[-1].append(value_200)
                        with _roots.heap.scope_context:
                            try:
                                value_201 = False
                                value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_201,))
                                value_203 = _Cell(value_202)
                                value_204 = _Vector([value_203], 1)
                                local_t2p_l21770_34118e47bb_204 = _roots.bind(_Cell(value_204))
                            finally:
                                _roots.heap.poll()
                            value_206 = _roots.keep(local_t2p_l21770_34118e47bb_204)
                            value_207 = _roots.keep(value_206)
                        value_208 = _Cell(value_207)
                        _roots.operands[-1].append(value_208)
                        value_209 = _Cell("callback")
                        _roots.operands[-1].append(value_209)
                        value_210 = _Cell(True)
                        _roots.operands[-1].append(value_210)
                        value_211 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_198, value_200, value_208, value_209, value_210)
                        _roots.operands[-1].append(value_211)
                    try:
                        value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[0].append(value_212)
                        return value_212
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_213 = _Cell("process")
                _roots.operands[-1].append(value_213)
                value_214 = _Cell(True)
                _roots.operands[-1].append(value_214)
                value_215 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_213, value_214)
                _roots.operands[-1].append(value_215)
                value_216 = _Cell(value_215)
                _roots.operands[-1].append(value_216)
                value_217 = _Cell("platform")
                _roots.operands[-1].append(value_217)
                value_218 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_216, value_217)
                _roots.operands[-1].append(value_218)
                value_219 = _Cell(value_218)
                _roots.operands[-1].append(value_219)
                value_220 = "darwin"
                value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_220,))
                _roots.operands[-1].append(value_221)
                value_222 = _Cell(value_221)
                _roots.operands[-1].append(value_222)
                value_223 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_219, value_222)
                value_224 = _roots.keep(not (value_223))
                value_225 = value_224
                value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_225,))
                _roots.operands[-1].append(value_226)
                value_227 = _Cell(value_226)
                _roots.operands[-1].append(value_227)
                value_228 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_227)
                if value_228:
                    with _roots.heap.statement_context:
                        value_229 = local_t2p_l21759_88a3fa3b0a_6.get()
                        _roots.operands[-1].append(value_229)
                        value_230 = _storage._copy_37f69ecb266d05(value_229, False)
                        _roots.operands[-1].append(value_230)
                        value_231 = _Cell(value_230)
                        _roots.operands[-1].append(value_231)
                        value_232 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_232)
                        value_233 = _Cell(value_232)
                        _roots.operands[-1].append(value_233)
                        with _roots.heap.scope_context:
                            try:
                                value_234 = True
                                value_235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_234,))
                                value_236 = _Cell(value_235)
                                value_237 = _Vector([value_236], 1)
                                local_t2p_l21771_6a6c323c05_237 = _roots.bind(_Cell(value_237))
                            finally:
                                _roots.heap.poll()
                            value_239 = _roots.keep(local_t2p_l21771_6a6c323c05_237)
                            value_240 = _roots.keep(value_239)
                        value_241 = _Cell(value_240)
                        _roots.operands[-1].append(value_241)
                        value_242 = _Cell("callback")
                        _roots.operands[-1].append(value_242)
                        value_243 = _Cell(True)
                        _roots.operands[-1].append(value_243)
                        value_244 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_231, value_233, value_241, value_242, value_243)
                        _roots.operands[-1].append(value_244)
                    try:
                        value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[0].append(value_245)
                        return value_245
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_246 = _Cell("systemPreferences")
                                        _roots.operands[-1].append(value_246)
                                        value_247 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainBi_7365ae9a2d(state, value_246)
                                        _roots.operands[-1].append(value_247)
                                        local_t2p_l21772_60781e5ed3_247 = _roots.bind(_Cell(value_247))
                                    with _roots.heap.statement_context:
                                        value_249 = local_t2p_l21772_60781e5ed3_247.get()
                                        _roots.operands[-1].append(value_249)
                                        value_250 = _storage._copy_37f69ecb266d05(value_249, False)
                                        _roots.operands[-1].append(value_250)
                                        value_251 = _Cell(value_250)
                                        _roots.operands[-1].append(value_251)
                                        value_252 = "askForMediaAccess"
                                        value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_252,))
                                        _roots.operands[-1].append(value_253)
                                        value_254 = _Cell(value_253)
                                        _roots.operands[-1].append(value_254)
                                        value_255 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_251, value_254)
                                        _roots.operands[-1].append(value_255)
                                        local_t2p_l21773_9ad3b031ac_255 = _roots.bind(_Cell(value_255))
                                    with _roots.heap.statement_context:
                                        value_257 = local_t2p_l21772_60781e5ed3_247.get()
                                        _roots.operands[-1].append(value_257)
                                        value_258 = _storage._copy_37f69ecb266d05(value_257, False)
                                        _roots.operands[-1].append(value_258)
                                        value_259 = _Cell(value_258)
                                        _roots.operands[-1].append(value_259)
                                        value_260 = local_t2p_l21773_9ad3b031ac_255.get()
                                        _roots.operands[-1].append(value_260)
                                        value_261 = _storage._copy_37f69ecb266d05(value_260, False)
                                        _roots.operands[-1].append(value_261)
                                        value_262 = _Cell(value_261)
                                        _roots.operands[-1].append(value_262)
                                        value_263 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_259, value_262)
                                        _roots.operands[-1].append(value_263)
                                        local_t2p_l21774_1a943495d6_263 = _roots.bind(_Cell(value_263))
                                    value_265 = local_t2p_l21774_1a943495d6_263.get()
                                    _roots.operands[-1].append(value_265)
                                    value_266 = _storage._copy_37f69ecb266d05(value_265, False)
                                    _roots.operands[-1].append(value_266)
                                    value_267 = _Cell(value_266)
                                    _roots.operands[-1].append(value_267)
                                    value_268 = local_t2p_l21772_60781e5ed3_247.get()
                                    _roots.operands[-1].append(value_268)
                                    value_269 = _storage._copy_37f69ecb266d05(value_268, False)
                                    _roots.operands[-1].append(value_269)
                                    value_270 = _Cell(value_269)
                                    _roots.operands[-1].append(value_270)
                                    value_271 = local_t2p_l21773_9ad3b031ac_255.get()
                                    _roots.operands[-1].append(value_271)
                                    value_272 = _storage._copy_37f69ecb266d05(value_271, False)
                                    _roots.operands[-1].append(value_272)
                                    value_273 = _Cell(value_272)
                                    _roots.operands[-1].append(value_273)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_274 = "microphone"
                                            value_275 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_274,))
                                            value_276 = _Cell(value_275)
                                            value_277 = _Vector([value_276], 1)
                                            local_t2p_l21775_8c59605a65_277 = _roots.bind(_Cell(value_277))
                                        finally:
                                            _roots.heap.poll()
                                        value_279 = _roots.keep(local_t2p_l21775_8c59605a65_277)
                                        value_280 = _roots.keep(value_279)
                                    value_281 = _Cell(value_280)
                                    _roots.operands[-1].append(value_281)
                                    value_282 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_267, value_270, value_273, value_281)
                                    _roots.operands[-1].append(value_282)
                                    value_283 = _roots.keep(value_282)
                                local_t2p_l21776_da70f37aea_283 = _roots.bind(_Cell(value_283))
                            with _roots.heap.statement_context:
                                value_285 = local_t2p_l21776_da70f37aea_283.get()
                                _roots.operands[-1].append(value_285)
                                value_286 = _storage._copy_37f69ecb266d05(value_285, False)
                                _roots.operands[-1].append(value_286)
                                value_287 = _Cell(value_286)
                                _roots.operands[-1].append(value_287)
                                value_288 = "then"
                                value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_288,))
                                _roots.operands[-1].append(value_289)
                                value_290 = _Cell(value_289)
                                _roots.operands[-1].append(value_290)
                                value_291 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_287, value_290)
                                _roots.operands[-1].append(value_291)
                                local_t2p_l21777_9ed1cfb634_291 = _roots.bind(_Cell(value_291))
                            with _roots.heap.statement_context:
                                value_293 = local_t2p_l21776_da70f37aea_283.get()
                                _roots.operands[-1].append(value_293)
                                value_294 = _storage._copy_37f69ecb266d05(value_293, False)
                                _roots.operands[-1].append(value_294)
                                value_295 = _Cell(value_294)
                                _roots.operands[-1].append(value_295)
                                value_296 = local_t2p_l21777_9ed1cfb634_291.get()
                                _roots.operands[-1].append(value_296)
                                value_297 = _storage._copy_37f69ecb266d05(value_296, False)
                                _roots.operands[-1].append(value_297)
                                value_298 = _Cell(value_297)
                                _roots.operands[-1].append(value_298)
                                value_299 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_295, value_298)
                                _roots.operands[-1].append(value_299)
                                local_t2p_l21778_8b64589259_299 = _roots.bind(_Cell(value_299))
                            value_301 = local_t2p_l21778_8b64589259_299.get()
                            _roots.operands[-1].append(value_301)
                            value_302 = _storage._copy_37f69ecb266d05(value_301, False)
                            _roots.operands[-1].append(value_302)
                            value_303 = _Cell(value_302)
                            _roots.operands[-1].append(value_303)
                            value_304 = local_t2p_l21776_da70f37aea_283.get()
                            _roots.operands[-1].append(value_304)
                            value_305 = _storage._copy_37f69ecb266d05(value_304, False)
                            _roots.operands[-1].append(value_305)
                            value_306 = _Cell(value_305)
                            _roots.operands[-1].append(value_306)
                            value_307 = local_t2p_l21777_9ed1cfb634_291.get()
                            _roots.operands[-1].append(value_307)
                            value_308 = _storage._copy_37f69ecb266d05(value_307, False)
                            _roots.operands[-1].append(value_308)
                            value_309 = _Cell(value_308)
                            _roots.operands[-1].append(value_309)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_310 = local_t2p_l21759_88a3fa3b0a_6.get()
                                    _roots.operands[-1].append(value_310)
                                    value_311 = _storage._copy_37f69ecb266d05(value_310, False)
                                    _roots.operands[-1].append(value_311)
                                    value_312 = _Cell(value_311)
                                    _roots.operands[-1].append(value_312)
                                    value_313 = _Cell("")
                                    _roots.operands[-1].append(value_313)
                                    value_314 = _Cell(0.0)
                                    _roots.operands[-1].append(value_314)
                                    value_315 = _Cell("() => { callback(false) }")
                                    _roots.operands[-1].append(value_315)
                                    value_316 = _Cell(False)
                                    _roots.operands[-1].append(value_316)
                                    value_317 = _Cell(True)
                                    _roots.operands[-1].append(value_317)
                                    value_318 = local_t2p_l21759_88a3fa3b0a_6.get()
                                    _roots.operands[-1].append(value_318)
                                    value_319 = _storage._copy_37f69ecb266d05(value_318, False)
                                    _roots.operands[-1].append(value_319)
                                    value_320 = _Cell(value_319)
                                    _roots.operands[-1].append(value_320)
                                    def value_321(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return fn_t2p_main_apps_desktop_src_microphone_per_9c0552e1d3(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_322 = capture0.get()
                                            value_323 = _storage._copy_37f69ecb266d05(value_322, True)
                                            value_324 = _Cell(value_323)
                                            return value_321(value_324)
                                        return _Function(fn_t2p_main_apps_desktop_src_microphone_per_9c0552e1d3, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_microphone_per_9c0552e1d3), (state, capture0,))
                                    value_325 = _roots.keep(value_321(value_320))
                                    value_326 = _Cell(value_325)
                                    _roots.operands[-1].append(value_326)
                                    value_327 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_313, value_314, value_315, value_316, value_317, value_326)
                                    _roots.operands[-1].append(value_327)
                                    value_328 = _Cell(value_327)
                                    _roots.operands[-1].append(value_328)
                                    value_329 = _roots.keep(_Vector([value_312, value_328], 2))
                                    local_t2p_l21779_8e48e88164_329 = _roots.bind(_Cell(value_329))
                                value_331 = _roots.keep(local_t2p_l21779_8e48e88164_329)
                                value_332 = _roots.keep(value_331)
                            value_333 = _Cell(value_332)
                            _roots.operands[-1].append(value_333)
                            value_334 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_303, value_306, value_309, value_333)
                            _roots.operands[-1].append(value_334)
                            value_335 = _roots.keep(value_334)
                    value_336 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                    _roots.operands[-1].append(value_336)
                    value_337 = _roots.keep(value_336)
            try:
                value_338 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_338)
                return value_338
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_microphone_per_585dac1749 = False
def fn_t2p_main_apps_desktop_src_microphone_per_585dac1749(state, local_t2p_l21780_1bcbc6ae7f_0, local_t2p_l21781_6fa95d3ffd_1, local_t2p_l21782_4d96a31dad_2, local_t2p_l21783_9c90b6fe9b_3, local_t2p_l21784_1e3abfa043_4):
    "Generated function: fn_t2p_main_apps_desktop_src_microphone_per_585dac1749"
    global _linked_fn_t2p_main_apps_desktop_src_microphone_per_585dac1749, unit_978244ecfe9e
    if not _linked_fn_t2p_main_apps_desktop_src_microphone_per_585dac1749:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_main_apps_desktop_src_microphone_per_585dac1749 = True
    with state._heap.frame(state, (local_t2p_l21780_1bcbc6ae7f_0, local_t2p_l21781_6fa95d3ffd_1, local_t2p_l21782_4d96a31dad_2, local_t2p_l21783_9c90b6fe9b_3, local_t2p_l21784_1e3abfa043_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l21780_1bcbc6ae7f_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l21784_1e3abfa043_4.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l21781_6fa95d3ffd_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l21782_4d96a31dad_2.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l21784_1e3abfa043_4.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(0.0)
                _roots.operands[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_18, value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l21784_1e3abfa043_4.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(1.0)
                _roots.operands[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_23, value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l21784_1e3abfa043_4.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(2.0)
                _roots.operands[-1].append(value_29)
                value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_28, value_29)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l21784_1e3abfa043_4.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(3.0)
                _roots.operands[-1].append(value_34)
                value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_33, value_34)
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = fn_t2p_main_apps_desktop_src_microphone_per_3ef8d8f9ae(state, value_8, value_10, value_13, value_16, value_21, value_26, value_31, value_36)
                _roots.operands[-1].append(value_37)
                _roots.operands[0].append(value_37)
                return value_37
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_microphone_per_1f07f552b5 = False
def fn_t2p_main_apps_desktop_src_microphone_per_1f07f552b5(state, local_t2p_l21785_27c4188c00_0, local_t2p_l21786_38348ac217_1, local_t2p_l21787_50e5c29279_2, local_t2p_l21788_e56907e8d1_3):
    "Generated function: fn_t2p_main_apps_desktop_src_microphone_per_1f07f552b5"
    global _linked_fn_t2p_main_apps_desktop_src_microphone_per_1f07f552b5, unit_978244ecfe9e
    if not _linked_fn_t2p_main_apps_desktop_src_microphone_per_1f07f552b5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_main_apps_desktop_src_microphone_per_1f07f552b5 = True
    with state._heap.frame(state, (local_t2p_l21785_27c4188c00_0, local_t2p_l21786_38348ac217_1, local_t2p_l21787_50e5c29279_2, local_t2p_l21788_e56907e8d1_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l21786_38348ac217_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l21788_e56907e8d1_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l21785_27c4188c00_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21788_e56907e8d1_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l21788_e56907e8d1_3.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(1.0)
                _roots.operands[-1].append(value_20)
                value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_19, value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = fn_t2p_main_apps_desktop_src_microphone_per_1a0469eacb(state, value_7, value_9, value_12, value_17, value_22)
                _roots.operands[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_apps_desktop_src_microphone_per_bbe78a3415(state):
    "Generated function: fn_t2p_main_apps_desktop_src_microphone_per_bbe78a3415"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_main_apps_desktop_src_microphone_per_16bb323728.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_main_apps_desktop_src_microphone_per_003e10ff41 = False
def fn_t2p_main_apps_desktop_src_microphone_per_003e10ff41(state):
    "Generated function: fn_t2p_main_apps_desktop_src_microphone_per_003e10ff41"
    global _linked_fn_t2p_main_apps_desktop_src_microphone_per_003e10ff41, unit_232313f05355
    if not _linked_fn_t2p_main_apps_desktop_src_microphone_per_003e10ff41:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_main_apps_desktop_src_microphone_per_003e10ff41 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("t2p_main_apps_desktop_src_microphone_permissions_ts:700")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell("installMicrophonePermissions")
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(2.0)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(True)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(True)
                _roots.operands[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_t2p_main_apps_desktop_src_microphone_per_1f07f552b5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_t2p_main_apps_desktop_src_microphone_per_1f07f552b5, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_microphone_per_1f07f552b5), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_microphone_per_7b52cae0dd = False
def fn_t2p_main_apps_desktop_src_microphone_per_7b52cae0dd(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_microphone_per_7b52cae0dd"
    global _linked_fn_t2p_main_apps_desktop_src_microphone_per_7b52cae0dd, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_microphone_per_7b52cae0dd:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_microphone_per_7b52cae0dd = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_main_apps_desktop_src_microphone_per_16bb323728.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_t2p_main_apps_desktop_src_microphone_per_87e3d3652d(state)
                    def clone():
                        return value_3()
                    return _Function(fn_t2p_main_apps_desktop_src_microphone_per_87e3d3652d, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_microphone_per_87e3d3652d), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_t2p_main_apps_desktop_src_microphone_per_0cf04fd94e(state)
                    def clone():
                        return value_6()
                    return _Function(fn_t2p_main_apps_desktop_src_microphone_per_0cf04fd94e, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_microphone_per_0cf04fd94e), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4344__8682efb106(state, value_2, value_5, value_8)
            with _roots.heap.statement_context:
                value_10 = state.global_t2p_main_apps_desktop_src_microphone_per_16bb323728.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_t2p_main_apps_desktop_src_microphone_per_3bc9cbafb8(state)
                    def clone():
                        return value_12()
                    return _Function(fn_t2p_main_apps_desktop_src_microphone_per_3bc9cbafb8, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_microphone_per_3bc9cbafb8), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_t2p_main_apps_desktop_src_microphone_per_3b607247dd(state)
                    def clone():
                        return value_15()
                    return _Function(fn_t2p_main_apps_desktop_src_microphone_per_3b607247dd, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_microphone_per_3b607247dd), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_7bc7c24c4f(state, value_11, value_14, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_microphone_per_14740f2800 = False
def fn_t2p_main_apps_desktop_src_microphone_per_14740f2800(state):
    "Generated function: fn_t2p_main_apps_desktop_src_microphone_per_14740f2800"
    global _linked_fn_t2p_main_apps_desktop_src_microphone_per_14740f2800, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_microphone_per_14740f2800:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_microphone_per_14740f2800 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l46336_136bc13482_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l46336_136bc13482_1)
                    value_4 = _roots.keep(value_3)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_1953____34eac2a8bd(state, value_5)
                _roots.operands[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_apps_desktop_src_microphone_per_01c663d10c(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_microphone_per_01c663d10c"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_main_apps_desktop_src_microphone_per_7b52cae0dd(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_apps_desktop_src_microphone_per_582229ec95(state):
    "Generated function: fn_t2p_main_apps_desktop_src_microphone_per_582229ec95"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_main_apps_desktop_src_microphone_per_14740f2800(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_apps_desktop_src_microphone_per_2543014f49(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_microphone_per_2543014f49"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_main_apps_desktop_src_microphone_per_01c663d10c(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
