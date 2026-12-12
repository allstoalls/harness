# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_web_document_t_b49d672cbd = False
def fn_t2p_main_apps_desktop_src_web_document_t_b49d672cbd(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_b49d672cbd"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_b49d672cbd, unit_51fda80c043a, unit_82c9f220f41e, unit_851cbb19034b, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_b49d672cbd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.desktop.src import web_document_7be508c1c6 as unit_82c9f220f41e
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_b49d672cbd = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_main_apps_desktop_src_web_document_t_b6286ececb.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                        _roots.operands[-1].append(value_3)
                        local_t2p_l21996_9b0f24b048_3 = _roots.bind(_Cell(value_3))
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l21996_9b0f24b048_3.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(".html")
                        _roots.operands[-1].append(value_8)
                        value_9 = "text/html; charset=utf-8"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_9,))
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_7, value_8, value_11)
                    with _roots.heap.statement_context:
                        value_13 = local_t2p_l21996_9b0f24b048_3.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(".js")
                        _roots.operands[-1].append(value_16)
                        value_17 = "text/javascript; charset=utf-8"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_17,))
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_15, value_16, value_19)
                    with _roots.heap.statement_context:
                        value_21 = local_t2p_l21996_9b0f24b048_3.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(".css")
                        _roots.operands[-1].append(value_24)
                        value_25 = "text/css; charset=utf-8"
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_25,))
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_23, value_24, value_27)
                    with _roots.heap.statement_context:
                        value_29 = local_t2p_l21996_9b0f24b048_3.get()
                        _roots.operands[-1].append(value_29)
                        value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell(".svg")
                        _roots.operands[-1].append(value_32)
                        value_33 = "image/svg+xml"
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_33,))
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_31, value_32, value_35)
                    with _roots.heap.statement_context:
                        value_37 = local_t2p_l21996_9b0f24b048_3.get()
                        _roots.operands[-1].append(value_37)
                        value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _roots.operands[-1].append(value_39)
                        value_40 = _Cell(".json")
                        _roots.operands[-1].append(value_40)
                        value_41 = "application/json"
                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_41,))
                        _roots.operands[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _roots.operands[-1].append(value_43)
                        value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_39, value_40, value_43)
                    with _roots.heap.statement_context:
                        value_45 = local_t2p_l21996_9b0f24b048_3.get()
                        _roots.operands[-1].append(value_45)
                        value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                        _roots.operands[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _roots.operands[-1].append(value_47)
                        value_48 = _Cell(".woff2")
                        _roots.operands[-1].append(value_48)
                        value_49 = "font/woff2"
                        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_49,))
                        _roots.operands[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _roots.operands[-1].append(value_51)
                        value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_47, value_48, value_51)
                    with _roots.heap.statement_context:
                        value_53 = local_t2p_l21996_9b0f24b048_3.get()
                        _roots.operands[-1].append(value_53)
                        value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                        _roots.operands[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _roots.operands[-1].append(value_55)
                        value_56 = _Cell(".png")
                        _roots.operands[-1].append(value_56)
                        value_57 = "image/png"
                        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_57,))
                        _roots.operands[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _roots.operands[-1].append(value_59)
                        value_60 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_55, value_56, value_59)
                    with _roots.heap.statement_context:
                        value_61 = local_t2p_l21996_9b0f24b048_3.get()
                        _roots.operands[-1].append(value_61)
                        value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                        _roots.operands[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _roots.operands[-1].append(value_63)
                        value_64 = _Cell(".ico")
                        _roots.operands[-1].append(value_64)
                        value_65 = "image/x-icon"
                        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_65,))
                        _roots.operands[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _roots.operands[-1].append(value_67)
                        value_68 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_63, value_64, value_67)
                    value_69 = local_t2p_l21996_9b0f24b048_3.get()
                    _roots.operands[-1].append(value_69)
                    value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                    _roots.operands[-1].append(value_70)
                    value_71 = _roots.keep(value_70)
                value_72 = _Cell(value_71)
                _roots.operands[-1].append(value_72)
                value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2, value_72)
            with _roots.heap.statement_context:
                value_74 = state.global_t2p_main_apps_desktop_src_web_document_t_88947fd7c7.get()
                _roots.operands[-1].append(value_74)
                value_75 = _Cell(value_74)
                _roots.operands[-1].append(value_75)
                value_76 = "<script>globalThis.__DSH_BOOT_READY__ = Promise.withResolvers()</script>"
                value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_76,))
                _roots.operands[-1].append(value_77)
                value_78 = _Cell(value_77)
                _roots.operands[-1].append(value_78)
                value_79 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_75, value_78)
            with _roots.heap.statement_context:
                value_80 = state.global_t2p_main_apps_desktop_src_web_document_t_3e057410ec.get()
                _roots.operands[-1].append(value_80)
                value_81 = _Cell(value_80)
                _roots.operands[-1].append(value_81)
                with _roots.heap.scope_context:
                    try:
                        value_82 = "set-cookie"
                        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_82,))
                        value_84 = _Cell(value_83)
                        value_85 = "content-encoding"
                        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_85,))
                        value_87 = _Cell(value_86)
                        value_88 = "content-length"
                        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_88,))
                        value_90 = _Cell(value_89)
                        value_91 = "transfer-encoding"
                        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_91,))
                        value_93 = _Cell(value_92)
                        value_94 = "connection"
                        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_94,))
                        value_96 = _Cell(value_95)
                        value_97 = "keep-alive"
                        value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_97,))
                        value_99 = _Cell(value_98)
                        value_100 = "te"
                        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_100,))
                        value_102 = _Cell(value_101)
                        value_103 = "trailer"
                        value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_103,))
                        value_105 = _Cell(value_104)
                        value_106 = "upgrade"
                        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_106,))
                        value_108 = _Cell(value_107)
                        value_109 = "proxy-authenticate"
                        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_109,))
                        value_111 = _Cell(value_110)
                        value_112 = "proxy-authorization"
                        value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_112,))
                        value_114 = _Cell(value_113)
                        value_115 = _Vector([value_84, value_87, value_90, value_93, value_96, value_99, value_102, value_105, value_108, value_111, value_114], 11)
                        local_t2p_l21997_3f2c40b3de_115 = _roots.bind(_Cell(value_115))
                    finally:
                        _roots.heap.poll()
                    value_117 = _roots.keep(local_t2p_l21997_3f2c40b3de_115)
                    value_118 = _roots.keep(value_117)
                value_119 = _Cell(value_118)
                _roots.operands[-1].append(value_119)
                value_120 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_119)
                _roots.operands[-1].append(value_120)
                value_121 = _Cell(value_120)
                _roots.operands[-1].append(value_121)
                value_122 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_81, value_121)
            with _roots.heap.statement_context:
                value_123 = state.global_t2p_main_apps_desktop_src_web_document_t_6200ffe844.get()
                _roots.operands[-1].append(value_123)
                value_124 = _Cell(value_123)
                _roots.operands[-1].append(value_124)
                value_125 = _Cell("/^\\/plugins\\//u")
                _roots.operands[-1].append(value_125)
                value_126 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_jsRegExpLiteral_35972___05d6ed0aeb(state, value_125)
                _roots.operands[-1].append(value_126)
                value_127 = _Cell(value_126)
                _roots.operands[-1].append(value_127)
                value_128 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_124, value_127)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_9360838d12 = False
def fn_t2p_main_apps_desktop_src_web_document_t_9360838d12(state, local_t2p_l22058_f6eebdb8f4_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_9360838d12"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_9360838d12, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_9360838d12:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_9360838d12 = True
    with state._heap.frame(state, (local_t2p_l22058_f6eebdb8f4_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22058_f6eebdb8f4_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l22058_f6eebdb8f4_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, value_3, value_7)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_dcb1b38e89 = False
def fn_t2p_main_apps_desktop_src_web_document_t_dcb1b38e89(state, local_t2p_l22069_06ad215205_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_dcb1b38e89"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_dcb1b38e89, unit_44c9e58930c8, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_dcb1b38e89:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_5 as unit_44c9e58930c8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_dcb1b38e89 = True
    with state._heap.frame(state, (local_t2p_l22069_06ad215205_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22069_06ad215205_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("url_1016")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l22069_06ad215205_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22069_06ad215205_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_44c9e58930c8.fn_t2p_main_apps_desktop_src_web_document_t_b8642a94dd(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_44c9e58930c8.fn_t2p_main_apps_desktop_src_web_document_t_b8642a94dd, invoke, clone, state._function_code(unit_44c9e58930c8.fn_t2p_main_apps_desktop_src_web_document_t_b8642a94dd), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_cccf108b91 = False
def fn_t2p_main_apps_desktop_src_web_document_t_cccf108b91(state, local_t2p_l22073_fd20fcb890_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_cccf108b91"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_cccf108b91, unit_0016c83a1c07, unit_51fda80c043a, unit_a28d0c353178, unit_be1e21d1ef0d, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_cccf108b91:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_3 as unit_0016c83a1c07
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_cccf108b91 = True
    with state._heap.frame(state, (local_t2p_l22073_fd20fcb890_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22073_fd20fcb890_0.get()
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
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                _roots.operands[-1].append(value_10)
                                local_t2p_l22074_489d3de3a6_10 = _roots.bind(_Cell(value_10))
                            with _roots.heap.statement_context:
                                value_12 = local_t2p_l22074_489d3de3a6_10.get()
                                _roots.operands[-1].append(value_12)
                                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                                _roots.operands[-1].append(value_13)
                                value_14 = _Cell(value_13)
                                _roots.operands[-1].append(value_14)
                                value_15 = _Cell("status")
                                _roots.operands[-1].append(value_15)
                                value_16 = 405.0
                                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_16,))
                                _roots.operands[-1].append(value_17)
                                value_18 = _Cell(value_17)
                                _roots.operands[-1].append(value_18)
                                value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_14, value_15, value_18)
                            value_20 = local_t2p_l22074_489d3de3a6_10.get()
                            _roots.operands[-1].append(value_20)
                            value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                            _roots.operands[-1].append(value_21)
                            value_22 = _roots.keep(value_21)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = _roots.keep(_Vector([value_9, value_23], 2))
                        local_t2p_l22075_2d36737695_24 = _roots.bind(_Cell(value_24))
                    value_26 = _roots.keep(local_t2p_l22075_2d36737695_24)
                    value_27 = _roots.keep(value_26)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_7, value_28)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_30)
            with _roots.heap.statement_context:
                value_32 = local_t2p_l22073_fd20fcb890_0.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                def value_34():
                    def invoke(argument0):
                        return unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_f9ea727ae1(state, _Cell(argument0))
                    def clone():
                        return value_34()
                    return _Function(unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_f9ea727ae1, invoke, clone, state._function_code(unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_f9ea727ae1), (state, ))
                value_35 = _roots.keep(value_34())
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_33, value_36)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_2408445973 = False
def fn_t2p_main_apps_desktop_src_web_document_t_2408445973(state, local_t2p_l22145_ba2bc59fa6_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_2408445973"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_2408445973, unit_a28d0c353178, unit_c9f498e38315, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_2408445973:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_0 as unit_c9f498e38315
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_2408445973 = True
    with state._heap.frame(state, (local_t2p_l22145_ba2bc59fa6_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22145_ba2bc59fa6_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = "name"
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4,))
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l22145_ba2bc59fa6_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10():
                    def invoke(argument0):
                        return unit_c9f498e38315.fn_t2p_main_apps_desktop_src_web_document_t_295e74004d(state, _Cell(argument0))
                    def clone():
                        return value_10()
                    return _Function(unit_c9f498e38315.fn_t2p_main_apps_desktop_src_web_document_t_295e74004d, invoke, clone, state._function_code(unit_c9f498e38315.fn_t2p_main_apps_desktop_src_web_document_t_295e74004d), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_9, value_12)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_236370fd25 = False
def fn_t2p_main_apps_desktop_src_web_document_t_236370fd25(state, local_t2p_l22161_d0c1bebfa7_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_236370fd25"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_236370fd25, unit_44c9e58930c8, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_236370fd25:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_5 as unit_44c9e58930c8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_236370fd25 = True
    with state._heap.frame(state, (local_t2p_l22161_d0c1bebfa7_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22161_d0c1bebfa7_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("origin_3252")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("origin")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(False)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_3, value_4, value_5, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l22161_d0c1bebfa7_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10():
                    def invoke(argument0):
                        return unit_44c9e58930c8.fn_t2p_main_apps_desktop_src_web_document_t_8a9f0ce671(state, _Cell(argument0))
                    def clone():
                        return value_10()
                    return _Function(unit_44c9e58930c8.fn_t2p_main_apps_desktop_src_web_document_t_8a9f0ce671, invoke, clone, state._function_code(unit_44c9e58930c8.fn_t2p_main_apps_desktop_src_web_document_t_8a9f0ce671), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_9, value_12)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_f78266f3b5 = False
def fn_t2p_main_apps_desktop_src_web_document_t_f78266f3b5(state, local_t2p_l22168_9259f6023a_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_f78266f3b5"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_f78266f3b5, unit_5168c8e763fe, unit_51fda80c043a, unit_8bbb157562b1, unit_a28d0c353178, unit_be1e21d1ef0d, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_f78266f3b5:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_8 as unit_5168c8e763fe
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_f78266f3b5 = True
    with state._heap.frame(state, (local_t2p_l22168_9259f6023a_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22168_9259f6023a_0.get()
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
                        value_8 = local_t2p_l22168_9259f6023a_0.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell("response_5341")
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_9, value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell("body")
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_12, value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                _roots.operands[-1].append(value_16)
                                local_t2p_l22169_a46687fefd_16 = _roots.bind(_Cell(value_16))
                            with _roots.heap.statement_context:
                                value_18 = local_t2p_l22169_a46687fefd_16.get()
                                _roots.operands[-1].append(value_18)
                                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                                _roots.operands[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _roots.operands[-1].append(value_20)
                                value_21 = _Cell("status")
                                _roots.operands[-1].append(value_21)
                                value_22 = local_t2p_l22168_9259f6023a_0.get()
                                _roots.operands[-1].append(value_22)
                                value_23 = _Cell(value_22)
                                _roots.operands[-1].append(value_23)
                                value_24 = _Cell("response_5341")
                                _roots.operands[-1].append(value_24)
                                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_23, value_24)
                                _roots.operands[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _roots.operands[-1].append(value_26)
                                value_27 = _Cell("status")
                                _roots.operands[-1].append(value_27)
                                value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_26, value_27)
                                _roots.operands[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _roots.operands[-1].append(value_29)
                                value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_20, value_21, value_29)
                            with _roots.heap.statement_context:
                                value_31 = local_t2p_l22169_a46687fefd_16.get()
                                _roots.operands[-1].append(value_31)
                                value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                                _roots.operands[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _roots.operands[-1].append(value_33)
                                value_34 = _Cell("headers")
                                _roots.operands[-1].append(value_34)
                                value_35 = local_t2p_l22168_9259f6023a_0.get()
                                _roots.operands[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _roots.operands[-1].append(value_36)
                                value_37 = _Cell("outgoing_5386")
                                _roots.operands[-1].append(value_37)
                                value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_36, value_37)
                                _roots.operands[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _roots.operands[-1].append(value_39)
                                value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_33, value_34, value_39)
                            value_41 = local_t2p_l22169_a46687fefd_16.get()
                            _roots.operands[-1].append(value_41)
                            value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                            _roots.operands[-1].append(value_42)
                            value_43 = _roots.keep(value_42)
                        value_44 = _Cell(value_43)
                        _roots.operands[-1].append(value_44)
                        value_45 = _roots.keep(_Vector([value_15, value_44], 2))
                        local_t2p_l22170_cad28e1083_45 = _roots.bind(_Cell(value_45))
                    value_47 = _roots.keep(local_t2p_l22170_cad28e1083_45)
                    value_48 = _roots.keep(value_47)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_7, value_49)
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_51)
            with _roots.heap.statement_context:
                value_53 = local_t2p_l22168_9259f6023a_0.get()
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                def value_55():
                    def invoke(argument0):
                        return unit_5168c8e763fe.fn_t2p_main_apps_desktop_src_web_document_t_23b3f3434d(state, _Cell(argument0))
                    def clone():
                        return value_55()
                    return _Function(unit_5168c8e763fe.fn_t2p_main_apps_desktop_src_web_document_t_23b3f3434d, invoke, clone, state._function_code(unit_5168c8e763fe.fn_t2p_main_apps_desktop_src_web_document_t_23b3f3434d), (state, ))
                value_56 = _roots.keep(value_55())
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_54, value_57)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_7c1447eabd = False
def fn_t2p_main_apps_desktop_src_web_document_t_7c1447eabd(state, local_t2p_l22223_6c60a8b131_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_7c1447eabd"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_7c1447eabd, unit_18a5f6f2a156, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_7c1447eabd:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_6 as unit_18a5f6f2a156
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_7c1447eabd = True
    with state._heap.frame(state, (local_t2p_l22223_6c60a8b131_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = local_t2p_l22223_6c60a8b131_0.get()
                        _roots.operands[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell("target_4933")
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_3, value_4)
                        _roots.operands[-1].append(value_5)
                        local_t2p_l22224_a41c3117fc_5 = _roots.bind(_Cell(value_5))
                    try:
                        value_7 = "search"
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_7,))
                        local_t2p_l22225_aa47e580cf_8 = _roots.bind(_Cell(value_8))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_10 = local_t2p_l22223_6c60a8b131_0.get()
                            _roots.operands[-1].append(value_10)
                            value_11 = _Cell(value_10)
                            _roots.operands[-1].append(value_11)
                            value_12 = _Cell("source_4752")
                            _roots.operands[-1].append(value_12)
                            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_11, value_12)
                            _roots.operands[-1].append(value_13)
                            value_14 = _Cell(value_13)
                            _roots.operands[-1].append(value_14)
                            value_15 = _Cell("search")
                            _roots.operands[-1].append(value_15)
                            value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_14, value_15)
                            _roots.operands[-1].append(value_16)
                            local_t2p_l22226_b70a33227e_16 = _roots.bind(_Cell(value_16))
                        with _roots.heap.statement_context:
                            value_18 = local_t2p_l22224_a41c3117fc_5.get()
                            _roots.operands[-1].append(value_18)
                            value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                            _roots.operands[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _roots.operands[-1].append(value_20)
                            value_21 = local_t2p_l22225_aa47e580cf_8.get()
                            _roots.operands[-1].append(value_21)
                            value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                            _roots.operands[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _roots.operands[-1].append(value_23)
                            value_24 = local_t2p_l22226_b70a33227e_16.get()
                            _roots.operands[-1].append(value_24)
                            value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                            _roots.operands[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _roots.operands[-1].append(value_26)
                            value_27 = _Cell(True)
                            _roots.operands[-1].append(value_27)
                            value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_20, value_23, value_26, value_27)
                        value_29 = local_t2p_l22226_b70a33227e_16.get()
                        _roots.operands[-1].append(value_29)
                        value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                        _roots.operands[-1].append(value_30)
                        value_31 = _roots.keep(value_30)
                    value_32 = _roots.keep(value_31)
            with _roots.heap.statement_context:
                value_33 = local_t2p_l22223_6c60a8b131_0.get()
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                def value_35():
                    def invoke(argument0):
                        return unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_1c58501bfa(state, _Cell(argument0))
                    def clone():
                        return value_35()
                    return _Function(unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_1c58501bfa, invoke, clone, state._function_code(unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_1c58501bfa), (state, ))
                value_36 = _roots.keep(value_35())
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_34, value_37)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_fbee349323 = False
def fn_t2p_main_apps_desktop_src_web_document_t_fbee349323(state, local_t2p_l22247_0523087ea8_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_fbee349323"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_fbee349323, unit_a28d0c353178, unit_dab6a25f0a7d
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_fbee349323:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_2 as unit_dab6a25f0a7d
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_fbee349323 = True
    with state._heap.frame(state, (local_t2p_l22247_0523087ea8_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22247_0523087ea8_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("source_4752")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l22247_0523087ea8_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22247_0523087ea8_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_dab6a25f0a7d.fn_t2p_main_apps_desktop_src_web_document_t_b4c6a10cc4(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_dab6a25f0a7d.fn_t2p_main_apps_desktop_src_web_document_t_b4c6a10cc4, invoke, clone, state._function_code(unit_dab6a25f0a7d.fn_t2p_main_apps_desktop_src_web_document_t_b4c6a10cc4), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_eeafc2e7c4 = False
def fn_t2p_main_apps_desktop_src_web_document_t_eeafc2e7c4(state):
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_eeafc2e7c4"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_eeafc2e7c4, unit_c9f498e38315
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_eeafc2e7c4:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_0 as unit_c9f498e38315
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_eeafc2e7c4 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_c9f498e38315.fn_t2p_main_apps_desktop_src_web_document_t_0c7de05a6e(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
