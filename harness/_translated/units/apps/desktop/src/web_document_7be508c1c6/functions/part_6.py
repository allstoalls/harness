# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_web_document_t_f2e2e3e10c = False
def fn_t2p_main_apps_desktop_src_web_document_t_f2e2e3e10c(state, local_t2p_l22003_a314dc4e3a_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_f2e2e3e10c"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_f2e2e3e10c, unit_44c9e58930c8, unit_51fda80c043a, unit_7b3fe7ddb961, unit_82c9f220f41e, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_be1e21d1ef0d, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_edcfcb5b6843, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_f2e2e3e10c:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_5 as unit_44c9e58930c8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.apps.desktop.src import web_document_7be508c1c6 as unit_82c9f220f41e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_f2e2e3e10c = True
    with state._heap.frame(state, (local_t2p_l22003_a314dc4e3a_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22003_a314dc4e3a_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("Response")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(True)
                _roots.operands[-1].append(value_5)
                value_6 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l22003_a314dc4e3a_0.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell("request_863")
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_9, value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell("method")
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_12, value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = "HEAD"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_16,))
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_15, value_18)
                        value_20 = value_19
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_20,))
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_22)
                        if value_23:
                            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                            _roots.operands[-1].append(value_25)
                            value_24 = value_25
                        else:
                            value_26 = local_t2p_l22003_a314dc4e3a_0.get()
                            _roots.operands[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _roots.operands[-1].append(value_27)
                            value_28 = _Cell("content_1583")
                            _roots.operands[-1].append(value_28)
                            value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_27, value_28)
                            _roots.operands[-1].append(value_29)
                            value_24 = value_29
                        value_30 = _Cell(value_24)
                        _roots.operands[-1].append(value_30)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                _roots.operands[-1].append(value_31)
                                local_t2p_l22004_611e860d63_31 = _roots.bind(_Cell(value_31))
                            with _roots.heap.statement_context:
                                value_33 = local_t2p_l22004_611e860d63_31.get()
                                _roots.operands[-1].append(value_33)
                                value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                                _roots.operands[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _roots.operands[-1].append(value_35)
                                value_36 = _Cell("headers")
                                _roots.operands[-1].append(value_36)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                        _roots.operands[-1].append(value_37)
                                        local_t2p_l22005_20a173ae1e_37 = _roots.bind(_Cell(value_37))
                                    with _roots.heap.statement_context:
                                        value_39 = local_t2p_l22005_20a173ae1e_37.get()
                                        _roots.operands[-1].append(value_39)
                                        value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                                        _roots.operands[-1].append(value_40)
                                        value_41 = _Cell(value_40)
                                        _roots.operands[-1].append(value_41)
                                        value_42 = _Cell("content-type")
                                        _roots.operands[-1].append(value_42)
                                        def value_43():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_44 = state.global_t2p_main_apps_desktop_src_web_document_t_b6286ececb.get()
                                                    _roots.operands[-1].append(value_44)
                                                    value_45 = _Cell(value_44)
                                                    _roots.operands[-1].append(value_45)
                                                    value_46 = _Cell("MIME")
                                                    _roots.operands[-1].append(value_46)
                                                    value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_45, value_46)
                                                    _roots.operands[-1].append(value_47)
                                                    value_48 = _Cell(value_47)
                                                    _roots.operands[-1].append(value_48)
                                                    value_49 = _Cell("extname")
                                                    _roots.operands[-1].append(value_49)
                                                    value_50 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainBi_7365ae9a2d(state, value_49)
                                                    _roots.operands[-1].append(value_50)
                                                    value_51 = _Cell(value_50)
                                                    _roots.operands[-1].append(value_51)
                                                    value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                                    _roots.operands[-1].append(value_52)
                                                    value_53 = _Cell(value_52)
                                                    _roots.operands[-1].append(value_53)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_54 = local_t2p_l22003_a314dc4e3a_0.get()
                                                            _roots.operands[-1].append(value_54)
                                                            value_55 = _Cell(value_54)
                                                            _roots.operands[-1].append(value_55)
                                                            value_56 = _Cell("target_1181")
                                                            _roots.operands[-1].append(value_56)
                                                            value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_55, value_56)
                                                            _roots.operands[-1].append(value_57)
                                                            value_58 = _Cell(value_57)
                                                            _roots.operands[-1].append(value_58)
                                                            value_59 = _roots.keep(_Vector([value_58], 1))
                                                            local_t2p_l22006_480d88a0b6_59 = _roots.bind(_Cell(value_59))
                                                        value_61 = _roots.keep(local_t2p_l22006_480d88a0b6_59)
                                                        value_62 = _roots.keep(value_61)
                                                    value_63 = _Cell(value_62)
                                                    _roots.operands[-1].append(value_63)
                                                    value_64 = _Cell("extname")
                                                    _roots.operands[-1].append(value_64)
                                                    value_65 = _Cell(True)
                                                    _roots.operands[-1].append(value_65)
                                                    value_66 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_51, value_53, value_63, value_64, value_65)
                                                    _roots.operands[-1].append(value_66)
                                                    value_67 = _Cell(value_66)
                                                    _roots.operands[-1].append(value_67)
                                                    value_68 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_48, value_67)
                                                    _roots.operands[-1].append(value_68)
                                                    local_t2p_l22007_2b3213f170_68 = _roots.bind(_Cell(value_68))
                                                value_70 = local_t2p_l22007_2b3213f170_68.get()
                                                _roots.operands[-1].append(value_70)
                                                value_71 = _storage._read_tag_37f69ecb266d05(value_70, _roots.operands[-1])
                                                value_72 = value_71 == 0
                                                value_73 = value_72
                                                if not value_72:
                                                    value_74 = local_t2p_l22007_2b3213f170_68.get()
                                                    _roots.operands[-1].append(value_74)
                                                    value_75 = _storage._read_tag_37f69ecb266d05(value_74, _roots.operands[-1])
                                                    value_76 = value_75 == 1
                                                    value_73 = value_76
                                                if value_73:
                                                    value_78 = "application/octet-stream"
                                                    value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_78,))
                                                    _roots.operands[-1].append(value_79)
                                                    value_77 = value_79
                                                else:
                                                    value_80 = local_t2p_l22007_2b3213f170_68.get()
                                                    _roots.operands[-1].append(value_80)
                                                    value_81 = _storage._copy_37f69ecb266d05(value_80, False)
                                                    _roots.operands[-1].append(value_81)
                                                    value_77 = value_81
                                                value_82 = _roots.keep(value_77)
                                            return value_82
                                        value_83 = _roots.keep(value_43())
                                        value_84 = _Cell(value_83)
                                        _roots.operands[-1].append(value_84)
                                        value_85 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_41, value_42, value_84)
                                    value_86 = local_t2p_l22005_20a173ae1e_37.get()
                                    _roots.operands[-1].append(value_86)
                                    value_87 = _storage._copy_37f69ecb266d05(value_86, False)
                                    _roots.operands[-1].append(value_87)
                                    value_88 = _roots.keep(value_87)
                                value_89 = _Cell(value_88)
                                _roots.operands[-1].append(value_89)
                                value_90 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_35, value_36, value_89)
                            value_91 = local_t2p_l22004_611e860d63_31.get()
                            _roots.operands[-1].append(value_91)
                            value_92 = _storage._copy_37f69ecb266d05(value_91, False)
                            _roots.operands[-1].append(value_92)
                            value_93 = _roots.keep(value_92)
                        value_94 = _Cell(value_93)
                        _roots.operands[-1].append(value_94)
                        value_95 = _roots.keep(_Vector([value_30, value_94], 2))
                        local_t2p_l22008_0c092a683c_95 = _roots.bind(_Cell(value_95))
                    value_97 = _roots.keep(local_t2p_l22008_0c092a683c_95)
                    value_98 = _roots.keep(value_97)
                value_99 = _Cell(value_98)
                _roots.operands[-1].append(value_99)
                value_100 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_7, value_99)
                _roots.operands[-1].append(value_100)
                value_101 = _Cell(value_100)
                _roots.operands[-1].append(value_101)
                value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_101)
            with _roots.heap.statement_context:
                value_103 = local_t2p_l22003_a314dc4e3a_0.get()
                _roots.operands[-1].append(value_103)
                value_104 = _Cell(value_103)
                _roots.operands[-1].append(value_104)
                def value_105():
                    def invoke(argument0):
                        return unit_44c9e58930c8.fn_t2p_main_apps_desktop_src_web_document_t_d871993031(state, _Cell(argument0))
                    def clone():
                        return value_105()
                    return _Function(unit_44c9e58930c8.fn_t2p_main_apps_desktop_src_web_document_t_d871993031, invoke, clone, state._function_code(unit_44c9e58930c8.fn_t2p_main_apps_desktop_src_web_document_t_d871993031), (state, ))
                value_106 = _roots.keep(value_105())
                value_107 = _Cell(value_106)
                _roots.operands[-1].append(value_107)
                value_108 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_104, value_107)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_0b723391c7 = False
def fn_t2p_main_apps_desktop_src_web_document_t_0b723391c7(state, local_t2p_l22130_62cacdf8e6_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_0b723391c7"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_0b723391c7, unit_232313f05355, unit_5e91689f0f2f, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_0b723391c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_1 as unit_5e91689f0f2f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_0b723391c7 = True
    with state._heap.frame(state, (local_t2p_l22130_62cacdf8e6_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22130_62cacdf8e6_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = local_t2p_l22130_62cacdf8e6_0.get()
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell("cookies_3188")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                        _roots.operands[-1].append(value_7)
                        local_t2p_l22131_94333f8b71_7 = _roots.bind(_Cell(value_7))
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l22131_94333f8b71_7.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = "remove"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_12,))
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_11, value_14)
                        _roots.operands[-1].append(value_15)
                        local_t2p_l22132_497e0cef22_15 = _roots.bind(_Cell(value_15))
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l22131_94333f8b71_7.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l22132_497e0cef22_15.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_19, value_22)
                        _roots.operands[-1].append(value_23)
                        local_t2p_l22133_a39439dc8a_23 = _roots.bind(_Cell(value_23))
                    value_25 = local_t2p_l22133_a39439dc8a_23.get()
                    _roots.operands[-1].append(value_25)
                    value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                    _roots.operands[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _roots.operands[-1].append(value_27)
                    value_28 = local_t2p_l22131_94333f8b71_7.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                    _roots.operands[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _roots.operands[-1].append(value_30)
                    value_31 = local_t2p_l22132_497e0cef22_15.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                    _roots.operands[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _roots.operands[-1].append(value_33)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_34 = local_t2p_l22130_62cacdf8e6_0.get()
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell("origin_3252")
                            _roots.operands[-1].append(value_36)
                            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_35, value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = local_t2p_l22130_62cacdf8e6_0.get()
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = _Cell("name_3296")
                            _roots.operands[-1].append(value_41)
                            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_40, value_41)
                            _roots.operands[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _roots.operands[-1].append(value_43)
                            value_44 = _roots.keep(_Vector([value_38, value_43], 2))
                            local_t2p_l22134_87b1af7015_44 = _roots.bind(_Cell(value_44))
                        value_46 = _roots.keep(local_t2p_l22134_87b1af7015_44)
                        value_47 = _roots.keep(value_46)
                    value_48 = _Cell(value_47)
                    _roots.operands[-1].append(value_48)
                    value_49 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_27, value_30, value_33, value_48)
                    _roots.operands[-1].append(value_49)
                    value_50 = _roots.keep(value_49)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_51)
            with _roots.heap.statement_context:
                value_53 = local_t2p_l22130_62cacdf8e6_0.get()
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                def value_55():
                    def invoke(argument0):
                        return unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_72e6e99ff2(state, _Cell(argument0))
                    def clone():
                        return value_55()
                    return _Function(unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_72e6e99ff2, invoke, clone, state._function_code(unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_72e6e99ff2), (state, ))
                value_56 = _roots.keep(value_55())
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_54, value_57)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_2d961cbe96 = False
def fn_t2p_main_apps_desktop_src_web_document_t_2d961cbe96(state, local_t2p_l22136_8ed91b2136_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_2d961cbe96"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_2d961cbe96, unit_0e7b2033a4cd, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_2d961cbe96:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_c as unit_0e7b2033a4cd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_2d961cbe96 = True
    with state._heap.frame(state, (local_t2p_l22136_8ed91b2136_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22136_8ed91b2136_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = local_t2p_l22136_8ed91b2136_0.get()
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell("name_3296")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                        _roots.operands[-1].append(value_7)
                        local_t2p_l22137_cb0968a712_7 = _roots.bind(_Cell(value_7))
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l22137_cb0968a712_7.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = "startsWith"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_12,))
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_11, value_14)
                        _roots.operands[-1].append(value_15)
                        local_t2p_l22138_b86d035a94_15 = _roots.bind(_Cell(value_15))
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l22137_cb0968a712_7.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l22138_b86d035a94_15.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_19, value_22)
                        _roots.operands[-1].append(value_23)
                        local_t2p_l22139_6bf7bb0d69_23 = _roots.bind(_Cell(value_23))
                    value_25 = local_t2p_l22139_6bf7bb0d69_23.get()
                    _roots.operands[-1].append(value_25)
                    value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                    _roots.operands[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _roots.operands[-1].append(value_27)
                    value_28 = local_t2p_l22137_cb0968a712_7.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                    _roots.operands[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _roots.operands[-1].append(value_30)
                    value_31 = local_t2p_l22138_b86d035a94_15.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                    _roots.operands[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _roots.operands[-1].append(value_33)
                    with _roots.heap.scope_context:
                        try:
                            value_34 = "dsh-auth-"
                            value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_34,))
                            value_36 = _Cell(value_35)
                            value_37 = _Vector([value_36], 1)
                            local_t2p_l22140_abe5bd8b86_37 = _roots.bind(_Cell(value_37))
                        finally:
                            _roots.heap.poll()
                        value_39 = _roots.keep(local_t2p_l22140_abe5bd8b86_37)
                        value_40 = _roots.keep(value_39)
                    value_41 = _Cell(value_40)
                    _roots.operands[-1].append(value_41)
                    value_42 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_27, value_30, value_33, value_41)
                    _roots.operands[-1].append(value_42)
                    value_43 = _roots.keep(value_42)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_44)
            with _roots.heap.statement_context:
                value_46 = local_t2p_l22136_8ed91b2136_0.get()
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                def value_48():
                    def invoke(argument0):
                        return unit_0e7b2033a4cd.fn_t2p_main_apps_desktop_src_web_document_t_276b3a94ec(state, _Cell(argument0))
                    def clone():
                        return value_48()
                    return _Function(unit_0e7b2033a4cd.fn_t2p_main_apps_desktop_src_web_document_t_276b3a94ec, invoke, clone, state._function_code(unit_0e7b2033a4cd.fn_t2p_main_apps_desktop_src_web_document_t_276b3a94ec), (state, ))
                value_49 = _roots.keep(value_48())
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_47, value_50)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_f4c4fddc9f = False
def fn_t2p_main_apps_desktop_src_web_document_t_f4c4fddc9f(state, local_t2p_l22141_2c6f945aaa_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_f4c4fddc9f"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_f4c4fddc9f, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_f4c4fddc9f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_f4c4fddc9f = True
    with state._heap.frame(state, (local_t2p_l22141_2c6f945aaa_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22141_2c6f945aaa_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return fn_t2p_main_apps_desktop_src_web_document_t_2d961cbe96(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(fn_t2p_main_apps_desktop_src_web_document_t_2d961cbe96, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_web_document_t_2d961cbe96), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_3, value_6)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_1e4f159b9e = False
def fn_t2p_main_apps_desktop_src_web_document_t_1e4f159b9e(state, local_t2p_l22148_e0a883d512_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_1e4f159b9e"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_1e4f159b9e, unit_5e91689f0f2f, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_1e4f159b9e:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_1 as unit_5e91689f0f2f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_1e4f159b9e = True
    with state._heap.frame(state, (local_t2p_l22148_e0a883d512_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22148_e0a883d512_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_10745___17d503cf77(state, value_3)
                if value_4:
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l22148_e0a883d512_0.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        def value_7():
                            def invoke(argument0):
                                return unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_74e7e40f39(state, _Cell(argument0))
                            def clone():
                                return value_7()
                            return _Function(unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_74e7e40f39, invoke, clone, state._function_code(unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_74e7e40f39), (state, ))
                        value_8 = _roots.keep(value_7())
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_6, value_9)
                else:
                    with _roots.heap.statement_context:
                        value_11 = local_t2p_l22148_e0a883d512_0.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        def value_13():
                            def invoke(argument0):
                                return unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_6bf1fce6bd(state, _Cell(argument0))
                            def clone():
                                return value_13()
                            return _Function(unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_6bf1fce6bd, invoke, clone, state._function_code(unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_6bf1fce6bd), (state, ))
                        value_14 = _roots.keep(value_13())
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_12, value_15)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_1d020e9d46 = False
def fn_t2p_main_apps_desktop_src_web_document_t_1d020e9d46(state, local_t2p_l22151_ddd7b243e7_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_1d020e9d46"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_1d020e9d46, unit_232313f05355, unit_44c9e58930c8, unit_51fda80c043a, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_1d020e9d46:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_5 as unit_44c9e58930c8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_1d020e9d46 = True
    with state._heap.frame(state, (local_t2p_l22151_ddd7b243e7_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22151_ddd7b243e7_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = local_t2p_l22151_ddd7b243e7_0.get()
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell("cookies_3188")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                        _roots.operands[-1].append(value_7)
                        local_t2p_l22152_43f3228858_7 = _roots.bind(_Cell(value_7))
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l22152_43f3228858_7.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = "get"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_12,))
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_11, value_14)
                        _roots.operands[-1].append(value_15)
                        local_t2p_l22153_3bf94b82c3_15 = _roots.bind(_Cell(value_15))
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l22152_43f3228858_7.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l22153_3bf94b82c3_15.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_19, value_22)
                        _roots.operands[-1].append(value_23)
                        local_t2p_l22154_f5402c73e1_23 = _roots.bind(_Cell(value_23))
                    value_25 = local_t2p_l22154_f5402c73e1_23.get()
                    _roots.operands[-1].append(value_25)
                    value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                    _roots.operands[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _roots.operands[-1].append(value_27)
                    value_28 = local_t2p_l22152_43f3228858_7.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                    _roots.operands[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _roots.operands[-1].append(value_30)
                    value_31 = local_t2p_l22153_3bf94b82c3_15.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                    _roots.operands[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _roots.operands[-1].append(value_33)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                    _roots.operands[-1].append(value_34)
                                    local_t2p_l22155_48038b8ca7_34 = _roots.bind(_Cell(value_34))
                                with _roots.heap.statement_context:
                                    value_36 = local_t2p_l22155_48038b8ca7_34.get()
                                    _roots.operands[-1].append(value_36)
                                    value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                                    _roots.operands[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _roots.operands[-1].append(value_38)
                                    value_39 = _Cell("url")
                                    _roots.operands[-1].append(value_39)
                                    value_40 = local_t2p_l22151_ddd7b243e7_0.get()
                                    _roots.operands[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _roots.operands[-1].append(value_41)
                                    value_42 = _Cell("origin_3252")
                                    _roots.operands[-1].append(value_42)
                                    value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_41, value_42)
                                    _roots.operands[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _roots.operands[-1].append(value_44)
                                    value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_38, value_39, value_44)
                                value_46 = local_t2p_l22155_48038b8ca7_34.get()
                                _roots.operands[-1].append(value_46)
                                value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                                _roots.operands[-1].append(value_47)
                                value_48 = _roots.keep(value_47)
                            value_49 = _Cell(value_48)
                            _roots.operands[-1].append(value_49)
                            value_50 = _roots.keep(_Vector([value_49], 1))
                            local_t2p_l22156_42d563ce5a_50 = _roots.bind(_Cell(value_50))
                        value_52 = _roots.keep(local_t2p_l22156_42d563ce5a_50)
                        value_53 = _roots.keep(value_52)
                    value_54 = _Cell(value_53)
                    _roots.operands[-1].append(value_54)
                    value_55 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_27, value_30, value_33, value_54)
                    _roots.operands[-1].append(value_55)
                    value_56 = _roots.keep(value_55)
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_57)
            with _roots.heap.statement_context:
                value_59 = local_t2p_l22151_ddd7b243e7_0.get()
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                def value_61():
                    def invoke(argument0):
                        return unit_44c9e58930c8.fn_t2p_main_apps_desktop_src_web_document_t_c531564d5c(state, _Cell(argument0))
                    def clone():
                        return value_61()
                    return _Function(unit_44c9e58930c8.fn_t2p_main_apps_desktop_src_web_document_t_c531564d5c, invoke, clone, state._function_code(unit_44c9e58930c8.fn_t2p_main_apps_desktop_src_web_document_t_c531564d5c), (state, ))
                value_62 = _roots.keep(value_61())
                value_63 = _Cell(value_62)
                _roots.operands[-1].append(value_63)
                value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_60, value_63)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_bf0030bcc6 = False
def fn_t2p_main_apps_desktop_src_web_document_t_bf0030bcc6(state, local_t2p_l22176_2da99dacb0_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_bf0030bcc6"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_bf0030bcc6, unit_5782a712917a, unit_89c14bc7799f, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_bf0030bcc6:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_f as unit_5782a712917a
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_a as unit_89c14bc7799f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_bf0030bcc6 = True
    with state._heap.frame(state, (local_t2p_l22176_2da99dacb0_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22176_2da99dacb0_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_5)
                if value_6:
                    with _roots.heap.statement_context:
                        value_7 = local_t2p_l22176_2da99dacb0_0.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        def value_9():
                            def invoke(argument0):
                                return unit_89c14bc7799f.fn_t2p_main_apps_desktop_src_web_document_t_9ec1a8216c(state, _Cell(argument0))
                            def clone():
                                return value_9()
                            return _Function(unit_89c14bc7799f.fn_t2p_main_apps_desktop_src_web_document_t_9ec1a8216c, invoke, clone, state._function_code(unit_89c14bc7799f.fn_t2p_main_apps_desktop_src_web_document_t_9ec1a8216c), (state, ))
                        value_10 = _roots.keep(value_9())
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_8, value_11)
                else:
                    with _roots.heap.statement_context:
                        value_13 = local_t2p_l22176_2da99dacb0_0.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        def value_15():
                            def invoke(argument0):
                                return unit_5782a712917a.fn_t2p_main_apps_desktop_src_web_document_t_f78266f3b5(state, _Cell(argument0))
                            def clone():
                                return value_15()
                            return _Function(unit_5782a712917a.fn_t2p_main_apps_desktop_src_web_document_t_f78266f3b5, invoke, clone, state._function_code(unit_5782a712917a.fn_t2p_main_apps_desktop_src_web_document_t_f78266f3b5), (state, ))
                        value_16 = _roots.keep(value_15())
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_14, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_8a830738a8 = False
def fn_t2p_main_apps_desktop_src_web_document_t_8a830738a8(state, local_t2p_l22187_6a882b61ae_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_8a830738a8"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_8a830738a8, unit_89c14bc7799f, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_8a830738a8:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_a as unit_89c14bc7799f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_8a830738a8 = True
    with state._heap.frame(state, (local_t2p_l22187_6a882b61ae_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22187_6a882b61ae_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("name_5440")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l22187_6a882b61ae_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22187_6a882b61ae_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_89c14bc7799f.fn_t2p_main_apps_desktop_src_web_document_t_b8c7dd08b1(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_89c14bc7799f.fn_t2p_main_apps_desktop_src_web_document_t_b8c7dd08b1, invoke, clone, state._function_code(unit_89c14bc7799f.fn_t2p_main_apps_desktop_src_web_document_t_b8c7dd08b1), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_300ddd18cd = False
def fn_t2p_main_apps_desktop_src_web_document_t_300ddd18cd(state, local_t2p_l22192_7a8bdf3e49_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_300ddd18cd"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_300ddd18cd, unit_0e7b2033a4cd, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_300ddd18cd:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_c as unit_0e7b2033a4cd
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_300ddd18cd = True
    with state._heap.frame(state, (local_t2p_l22192_7a8bdf3e49_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22192_7a8bdf3e49_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("name_5440")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("name")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(False)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_3, value_4, value_5, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l22192_7a8bdf3e49_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10():
                    def invoke(argument0):
                        return unit_0e7b2033a4cd.fn_t2p_main_apps_desktop_src_web_document_t_ed6d79d8ed(state, _Cell(argument0))
                    def clone():
                        return value_10()
                    return _Function(unit_0e7b2033a4cd.fn_t2p_main_apps_desktop_src_web_document_t_ed6d79d8ed, invoke, clone, state._function_code(unit_0e7b2033a4cd.fn_t2p_main_apps_desktop_src_web_document_t_ed6d79d8ed), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_9, value_12)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_ea44da5cb5 = False
def fn_t2p_main_apps_desktop_src_web_document_t_ea44da5cb5(state, local_t2p_l22201_62e105598a_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_ea44da5cb5"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_ea44da5cb5, unit_51fda80c043a, unit_7124c91980c3, unit_8bbb157562b1, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_ea44da5cb5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_d as unit_7124c91980c3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_ea44da5cb5 = True
    with state._heap.frame(state, (local_t2p_l22201_62e105598a_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22201_62e105598a_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                        _roots.operands[-1].append(value_4)
                        local_t2p_l22202_ac91513800_4 = _roots.bind(_Cell(value_4))
                    with _roots.heap.statement_context:
                        value_6 = local_t2p_l22202_ac91513800_4.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell("method")
                        _roots.operands[-1].append(value_9)
                        value_10 = local_t2p_l22201_62e105598a_0.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell("request_4675")
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_11, value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell("method")
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_14, value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_8, value_9, value_17)
                    with _roots.heap.statement_context:
                        value_19 = local_t2p_l22202_ac91513800_4.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell("headers")
                        _roots.operands[-1].append(value_22)
                        value_23 = local_t2p_l22201_62e105598a_0.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell("headers_5032")
                        _roots.operands[-1].append(value_25)
                        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_24, value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_21, value_22, value_27)
                    with _roots.heap.statement_context:
                        value_29 = local_t2p_l22202_ac91513800_4.get()
                        _roots.operands[-1].append(value_29)
                        value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell("body")
                        _roots.operands[-1].append(value_32)
                        value_33 = local_t2p_l22201_62e105598a_0.get()
                        _roots.operands[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell("request_4675")
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_34, value_35)
                        _roots.operands[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _roots.operands[-1].append(value_37)
                        value_38 = _Cell("body")
                        _roots.operands[-1].append(value_38)
                        value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_37, value_38)
                        _roots.operands[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_31, value_32, value_40)
                    with _roots.heap.statement_context:
                        value_42 = local_t2p_l22202_ac91513800_4.get()
                        _roots.operands[-1].append(value_42)
                        value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                        _roots.operands[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _roots.operands[-1].append(value_44)
                        value_45 = _Cell("signal")
                        _roots.operands[-1].append(value_45)
                        value_46 = local_t2p_l22201_62e105598a_0.get()
                        _roots.operands[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _roots.operands[-1].append(value_47)
                        value_48 = _Cell("request_4675")
                        _roots.operands[-1].append(value_48)
                        value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_47, value_48)
                        _roots.operands[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        value_51 = _Cell("signal")
                        _roots.operands[-1].append(value_51)
                        value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_50, value_51)
                        _roots.operands[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _roots.operands[-1].append(value_53)
                        value_54 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_44, value_45, value_53)
                    with _roots.heap.statement_context:
                        value_55 = local_t2p_l22202_ac91513800_4.get()
                        _roots.operands[-1].append(value_55)
                        value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                        _roots.operands[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _roots.operands[-1].append(value_57)
                        value_58 = _Cell("duplex")
                        _roots.operands[-1].append(value_58)
                        value_59 = "half"
                        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_59,))
                        _roots.operands[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _roots.operands[-1].append(value_61)
                        value_62 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_57, value_58, value_61)
                    with _roots.heap.statement_context:
                        value_63 = local_t2p_l22202_ac91513800_4.get()
                        _roots.operands[-1].append(value_63)
                        value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                        _roots.operands[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _roots.operands[-1].append(value_65)
                        value_66 = _Cell("redirect")
                        _roots.operands[-1].append(value_66)
                        value_67 = "manual"
                        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_67,))
                        _roots.operands[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _roots.operands[-1].append(value_69)
                        value_70 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_65, value_66, value_69)
                    value_71 = local_t2p_l22202_ac91513800_4.get()
                    _roots.operands[-1].append(value_71)
                    value_72 = _storage._copy_37f69ecb266d05(value_71, False)
                    _roots.operands[-1].append(value_72)
                    value_73 = _roots.keep(value_72)
                value_74 = _Cell(value_73)
                _roots.operands[-1].append(value_74)
                value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_74)
            with _roots.heap.statement_context:
                value_76 = local_t2p_l22201_62e105598a_0.get()
                _roots.operands[-1].append(value_76)
                value_77 = _Cell(value_76)
                _roots.operands[-1].append(value_77)
                def value_78():
                    def invoke(argument0):
                        return unit_7124c91980c3.fn_t2p_main_apps_desktop_src_web_document_t_974ef5cb31(state, _Cell(argument0))
                    def clone():
                        return value_78()
                    return _Function(unit_7124c91980c3.fn_t2p_main_apps_desktop_src_web_document_t_974ef5cb31, invoke, clone, state._function_code(unit_7124c91980c3.fn_t2p_main_apps_desktop_src_web_document_t_974ef5cb31), (state, ))
                value_79 = _roots.keep(value_78())
                value_80 = _Cell(value_79)
                _roots.operands[-1].append(value_80)
                value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_77, value_80)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_1c58501bfa = False
def fn_t2p_main_apps_desktop_src_web_document_t_1c58501bfa(state, local_t2p_l22221_77662a405c_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_1c58501bfa"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_1c58501bfa, unit_3752c4612e87, unit_8bbb157562b1, unit_a28d0c353178, unit_be1e21d1ef0d, unit_de618a50001c
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_1c58501bfa:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_b as unit_3752c4612e87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_1c58501bfa = True
    with state._heap.frame(state, (local_t2p_l22221_77662a405c_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22221_77662a405c_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("Headers")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(True)
                _roots.operands[-1].append(value_5)
                value_6 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l22221_77662a405c_0.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell("request_4675")
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_9, value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell("headers")
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_12, value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = _roots.keep(_Vector([value_15], 1))
                        local_t2p_l22222_59b3e3fcc6_16 = _roots.bind(_Cell(value_16))
                    value_18 = _roots.keep(local_t2p_l22222_59b3e3fcc6_16)
                    value_19 = _roots.keep(value_18)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_7, value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_22)
            with _roots.heap.statement_context:
                value_24 = local_t2p_l22221_77662a405c_0.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                def value_26():
                    def invoke(argument0):
                        return unit_3752c4612e87.fn_t2p_main_apps_desktop_src_web_document_t_850b07202c(state, _Cell(argument0))
                    def clone():
                        return value_26()
                    return _Function(unit_3752c4612e87.fn_t2p_main_apps_desktop_src_web_document_t_850b07202c, invoke, clone, state._function_code(unit_3752c4612e87.fn_t2p_main_apps_desktop_src_web_document_t_850b07202c), (state, ))
                value_27 = _roots.keep(value_26())
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_25, value_28)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_1d46909887 = False
def fn_t2p_main_apps_desktop_src_web_document_t_1d46909887(state, local_t2p_l22253_98130d465d_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_1d46909887"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_1d46909887, unit_5920d7f6a35c, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_1d46909887:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_9 as unit_5920d7f6a35c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_1d46909887 = True
    with state._heap.frame(state, (local_t2p_l22253_98130d465d_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22253_98130d465d_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("host_4693")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l22253_98130d465d_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22253_98130d465d_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_5920d7f6a35c.fn_t2p_main_apps_desktop_src_web_document_t_d17d9e6058(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_5920d7f6a35c.fn_t2p_main_apps_desktop_src_web_document_t_d17d9e6058, invoke, clone, state._function_code(unit_5920d7f6a35c.fn_t2p_main_apps_desktop_src_web_document_t_d17d9e6058), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_50c1f95dc6 = False
def fn_t2p_main_apps_desktop_src_web_document_t_50c1f95dc6(state):
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_50c1f95dc6"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_50c1f95dc6, unit_c20380890349
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_50c1f95dc6:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_4 as unit_c20380890349
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_50c1f95dc6 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_c20380890349.fn_t2p_main_apps_desktop_src_web_document_t_1afa919969(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
