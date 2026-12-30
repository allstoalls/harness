# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
from pcc_js.runtime._support import _Context, _default_context
from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_1 as unit_010ddc700f9b
from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_a as unit_015e0cf98f5c
from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_1 as unit_0318d9b8e7b9
from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_7 as unit_0562ff66fac8
from harness._translated.units.apps.web.bootstrap import boot_3_theme_6afbff5f4e as unit_0657afd1c2b2
from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_d as unit_09df672743ae
from harness._translated.units.vendor.cordis.src import service_63c5c67b13 as unit_129ce135bd01
from harness._translated.units.vendor.cordis.src import registry_40afbe69bf as unit_14789ed3641d
from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_1 as unit_17b1a78e7b29
from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_2 as unit_17c2fe8cd71e
from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_1 as unit_18aded78191e
from harness._translated.units.apps.web.src import node_module_stub_5666e52859 as unit_1f76fb9e9aca
from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_7 as unit_1fbbf905b949
from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_4 as unit_218395ffc2aa
from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_d as unit_22cf4059b657
from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_1 as unit_259fa5880ff7
from harness._translated.units.apps.web.src import main_0e30fd41d1 as unit_2937b0e65c54
from harness._translated.units.vendor.cosmokit.src import array_0db72910a2 as unit_29f6652d3145
from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_1 as unit_2ba5cc3acfc5
from harness._translated.units.packages.client.ui_theme.lib.styles import brand_font_a14a902a6d as unit_2f2a7beecd57
from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_1 as unit_36328be6458a
from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_f as unit_40369aa6799f
from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_3 as unit_50f65670d49d
from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_b as unit_51791948b70b
from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_2 as unit_55be0e491afa
from harness._translated.units.packages.client.web.src import boot_page_ac95f76a67 as unit_570d2b67ab79
from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
from harness._translated.units.vendor.cosmokit.src import volatile_8d75acbcf9 as unit_5d9771473774
from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
from harness._translated.units.packages.client.web.src.window_drag import regions_ab5c4fc5c5 as unit_5f09182f196e
from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_9 as unit_5f3557233179
from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_1 as unit_6054ff1ac67d
from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_7 as unit_609d2319c44d
from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_b as unit_633a2436f9b6
from harness._translated.units.vendor.loader.src import index_b5ef427193 as unit_67d294ad5d03
from harness._translated.units.packages.client.web.src import loader_status_0425777b31 as unit_680ca2b4839a
from harness._translated.units.packages.client.web.src import index_4704cf0ba7 as unit_6848f9fdaa5d
from harness._translated.units.packages.client.web.lib import base_813401ed90 as unit_6c074d8669d7
from harness._translated.units.vendor.cosmokit.src import time_f0552954c7 as unit_6c5b35cf2654
from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_1 as unit_6dba4ea30aa8
from harness._translated.units.packages.client.web.lib import boot_page_module_2c58c0e100 as unit_708857095e78
from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_1 as unit_71f191ac0b89
from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_7 as unit_7e146a847f0c
from harness._translated.units.packages.client.web.src import seed_0bc9dab680 as unit_7f5e3bef4316
from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_7 as unit_8072cb8ae5db
from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_7 as unit_80b983c76c91
from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_0 as unit_8280125bd534
from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_9 as unit_835ed3e487d3
from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_7 as unit_8503b917afb1
from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_a as unit_85a185a4b744
from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
from harness._translated.units.packages.client.web.src import apply_injections_b2fabefb5d as unit_878443450893
from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_a as unit_8cb2786f2d0d
from harness._translated.units.apps.web.bootstrap import chunk_rolldown_runtime_0d2841b8bd as unit_8dcae54a4582
from harness._translated.units.apps.web.bootstrap import boot_0_script_4a730e9bb1 as unit_91049fe1db08
from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_79 as unit_92acebb02250
from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_6 as unit_940be905919c
from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_1 as unit_963808828b0a
from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_2 as unit_968afcee9ac7
from harness._translated.units.vendor.loader.src import internal_8c65d5718f as unit_98de00645690
from harness._translated.units.packages.client.web.src import mount_5baeb50588 as unit_9c5df2260528
from harness._translated.units.apps.web.bootstrap import chunk_react_jsx_runtime_7b4a276978 as unit_9d44f8c88401
from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_7 as unit_9e9201baafa1
from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_7 as unit_a08a743a62ea
from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
from harness._translated.units.apps.web.bootstrap import chunk_react_dom_dc2549af8c as unit_a3318a38934e
from harness._translated.units.apps.web.bootstrap import boot_4_ready_94dfbc5bf6 as unit_a33bea6812e1
from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_a as unit_ada3219970d7
from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_1 as unit_b0415463b923
from harness._translated.units.apps.web.src import main_517e1afd1c as unit_b1b1f59cbf3f
from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_5 as unit_b350aa6fa179
from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_1 as unit_b3bec980459e
from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_7 as unit_b4b7c03c12ae
from harness._translated.units.vendor.loader.src.config import diff_7af47fbe1c as unit_b6c9d80ab5be
from harness._translated.units.apps.web.src import main_828841d560 as unit_b70bec4e12f7
from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_f as unit_b90ca878708d
from harness._translated.units.vendor.cordis.src import context_e0bdbf8e4b as unit_b9f644c79035
from harness._translated.units.vendor.cosmokit.src import string_f422c61a4a as unit_c29ca5dca329
from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_1 as unit_c3c968ffd7f3
from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_e as unit_cf49a410868e
from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_7 as unit_d52fb743b474
from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_1 as unit_d991cce2623a
from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_f as unit_d9c6204afeab
from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_b as unit_dbe011b8fed4
from harness._translated.units.vendor.cosmokit.src import misc_908289ddfb as unit_dbeee1d3e2c3
from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_9 as unit_dde71f1f5d0a
from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_7 as unit_e1a6172a35cc
from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_d as unit_e747652a7159
from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
from harness._translated.units.packages.client.web.src import platform_0875dea7e8 as unit_f0d83459cae0
from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_6 as unit_f2361ae0656e
from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_d as unit_f31d911e58cc
from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_0 as unit_f50538ca2d77
from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_1 as unit_f5cfba8240aa
from harness._translated.units.packages.client.web.src.window_drag import recall_cc8d3fc9ae as unit_f7c13dabac4e
from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_7 as unit_f7fbc2355203
from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_7 as unit_fab99a42d54c
from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_7 as unit_fabee925a72d
from harness._translated.units.apps.web.bootstrap import boot_2_global_5cd367c43e as unit_fb9171952b47
from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_10 as unit_fd53ac921e78
from harness._translated.units.compiler import vite_external_9aeb8d59b4d483ca6298e9a450fbf37dfd2b4c63990135ab1d040d76314087ec_c585472cee as unit_fed040b8f04d
from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_7 as unit_ff604e797b52
from pcc_electron.runtime._program import _initialize as initialize_pcc_electron
from pcc_js.runtime._program import _initialize as initialize_pcc_js
from pcc_node_runtime.runtime._program import _initialize as initialize_pcc_node_runtime
from pcc_npm_immer._program import _initialize as initialize_pcc_npm_immer
from pcc_npm_zod._program import _initialize as initialize_pcc_npm_zod
from pcc_npm_zustand._program import _initialize as initialize_pcc_npm_zustand
from pcc_web.runtime._program import _initialize as initialize_pcc_web
def _initialize_globals(state):
    with state._heap.frame(state, ()) as _roots:
        pass
        value_1 = _roots.keep(None)
        state.global_t2p_css_0439a89342baa3499ff3c3c1140a4d31_7a8ff1e612 = _Cell(value_1, True)
        state._global_roots.append(state.global_t2p_css_0439a89342baa3499ff3c3c1140a4d31_7a8ff1e612)
        value_2 = _roots.keep(None)
        state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062 = _Cell(value_2, True)
        state._global_roots.append(state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062)
        value_3 = _roots.keep(None)
        state.global_vendor_cosmokit_src_misc_ts__initializat_8202e62dcf = _Cell(value_3, True)
        state._global_roots.append(state.global_vendor_cosmokit_src_misc_ts__initializat_8202e62dcf)
        value_4 = _roots.keep(None)
        state.global_vendor_cosmokit_src_array_ts_t2p_module__2a183490bd = _Cell(value_4, True)
        state._global_roots.append(state.global_vendor_cosmokit_src_array_ts_t2p_module__2a183490bd)
        value_5 = _roots.keep(None)
        state.global_vendor_cosmokit_src_array_ts__initializa_6230a82abf = _Cell(value_5, True)
        state._global_roots.append(state.global_vendor_cosmokit_src_array_ts__initializa_6230a82abf)
        value_6 = _roots.keep(None)
        state.global_vendor_cosmokit_src_volatile_ts_write_86_e79a749284 = _Cell(value_6, True)
        state._global_roots.append(state.global_vendor_cosmokit_src_volatile_ts_write_86_e79a749284)
        value_7 = _roots.keep(None)
        state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137 = _Cell(value_7, True)
        state._global_roots.append(state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137)
        value_8 = _roots.keep(None)
        state.global_vendor_cosmokit_src_volatile_ts__initial_a1413fc90f = _Cell(value_8, True)
        state._global_roots.append(state.global_vendor_cosmokit_src_volatile_ts__initial_a1413fc90f)
        value_9 = _roots.keep(None)
        state.global_vendor_cosmokit_src_types_ts_Binary_1319_f32c0eee78 = _Cell(value_9, True)
        state._global_roots.append(state.global_vendor_cosmokit_src_types_ts_Binary_1319_f32c0eee78)
        value_10 = _roots.keep(None)
        state.global_vendor_cosmokit_src_types_ts_base64ToArr_d3099c0403 = _Cell(value_10, True)
        state._global_roots.append(state.global_vendor_cosmokit_src_types_ts_base64ToArr_d3099c0403)
        value_11 = _roots.keep(None)
        state.global_vendor_cosmokit_src_types_ts_arrayBuffer_b4ee1204e4 = _Cell(value_11, True)
        state._global_roots.append(state.global_vendor_cosmokit_src_types_ts_arrayBuffer_b4ee1204e4)
        value_12 = _roots.keep(None)
        state.global_vendor_cosmokit_src_types_ts_hexToArrayB_0a8fb61ef6 = _Cell(value_12, True)
        state._global_roots.append(state.global_vendor_cosmokit_src_types_ts_hexToArrayB_0a8fb61ef6)
        value_13 = _roots.keep(None)
        state.global_vendor_cosmokit_src_types_ts_arrayBuffer_96d78f8535 = _Cell(value_13, True)
        state._global_roots.append(state.global_vendor_cosmokit_src_types_ts_arrayBuffer_96d78f8535)
        value_14 = _roots.keep(None)
        state.global_vendor_cosmokit_src_types_ts_t2p_module__99ef1c9c91 = _Cell(value_14, True)
        state._global_roots.append(state.global_vendor_cosmokit_src_types_ts_t2p_module__99ef1c9c91)
        value_15 = _roots.keep(None)
        state.global_vendor_cosmokit_src_types_ts__initializa_e7bafaa0f8 = _Cell(value_15, True)
        state._global_roots.append(state.global_vendor_cosmokit_src_types_ts__initializa_e7bafaa0f8)
        value_16 = _roots.keep(None)
        state.global_vendor_cosmokit_src_string_ts_camelize_1_8c52325fff = _Cell(value_16, True)
        state._global_roots.append(state.global_vendor_cosmokit_src_string_ts_camelize_1_8c52325fff)
        value_17 = _roots.keep(None)
        state.global_vendor_cosmokit_src_string_ts_hyphenate__23a0a28380 = _Cell(value_17, True)
        state._global_roots.append(state.global_vendor_cosmokit_src_string_ts_hyphenate__23a0a28380)
        value_18 = _roots.keep(None)
        state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7 = _Cell(value_18, True)
        state._global_roots.append(state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7)
        value_19 = _roots.keep(None)
        state.global_vendor_cosmokit_src_string_ts__initializ_fb378d43d1 = _Cell(value_19, True)
        state._global_roots.append(state.global_vendor_cosmokit_src_string_ts__initializ_fb378d43d1)
        value_20 = _roots.keep(None)
        state.global_vendor_cosmokit_src_time_ts_Time_76____824ce94807 = _Cell(value_20, True)
        state._global_roots.append(state.global_vendor_cosmokit_src_time_ts_Time_76____824ce94807)
        value_21 = _roots.keep(None)
        state.global_vendor_cosmokit_src_time_ts_t2p_module_r_5de8b3c7ad = _Cell(value_21, True)
        state._global_roots.append(state.global_vendor_cosmokit_src_time_ts_t2p_module_r_5de8b3c7ad)
        value_22 = _roots.keep(None)
        state.global_vendor_cosmokit_src_time_ts__initializat_8515b8bea4 = _Cell(value_22, True)
        state._global_roots.append(state.global_vendor_cosmokit_src_time_ts__initializat_8515b8bea4)
        value_23 = _roots.keep(None)
        state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459 = _Cell(value_23, True)
        state._global_roots.append(state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459)
        value_24 = _roots.keep(None)
        state.global_vendor_cosmokit_src_index_ts__initializa_bedc4a3303 = _Cell(value_24, True)
        state._global_roots.append(state.global_vendor_cosmokit_src_index_ts__initializa_bedc4a3303)
        value_25 = _roots.keep(None)
        state.global_vendor_cordis_src_utils_ts_DisposableLis_39fe568ea7 = _Cell(value_25, True)
        state._global_roots.append(state.global_vendor_cordis_src_utils_ts_DisposableLis_39fe568ea7)
        value_26 = _roots.keep(None)
        state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a = _Cell(value_26, True)
        state._global_roots.append(state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a)
        value_27 = _roots.keep(None)
        state.global_vendor_cordis_src_utils_ts_GeneratorFunc_9f15a4c321 = _Cell(value_27, True)
        state._global_roots.append(state.global_vendor_cordis_src_utils_ts_GeneratorFunc_9f15a4c321)
        value_28 = _roots.keep(None)
        state.global_vendor_cordis_src_utils_ts_AsyncGenerato_56857a01f8 = _Cell(value_28, True)
        state._global_roots.append(state.global_vendor_cordis_src_utils_ts_AsyncGenerato_56857a01f8)
        value_29 = _roots.keep(None)
        state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f = _Cell(value_29, True)
        state._global_roots.append(state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f)
        value_30 = _roots.keep(None)
        state.global_vendor_cordis_src_utils_ts__initializati_bdcbb11797 = _Cell(value_30, True)
        state._global_roots.append(state.global_vendor_cordis_src_utils_ts__initializati_bdcbb11797)
        value_31 = _roots.keep(None)
        state.global_vendor_cordis_src_fiber_ts_kValidationEr_f38983d647 = _Cell(value_31, True)
        state._global_roots.append(state.global_vendor_cordis_src_fiber_ts_kValidationEr_f38983d647)
        value_32 = _roots.keep(None)
        state.global_vendor_cordis_src_fiber_ts_ValidationErr_64ec992c04 = _Cell(value_32, True)
        state._global_roots.append(state.global_vendor_cordis_src_fiber_ts_ValidationErr_64ec992c04)
        value_33 = _roots.keep(None)
        state.global_vendor_cordis_src_fiber_ts_effectInertia_15fe4518b4 = _Cell(value_33, True)
        state._global_roots.append(state.global_vendor_cordis_src_fiber_ts_effectInertia_15fe4518b4)
        value_34 = _roots.keep(None)
        state.global_vendor_cordis_src_fiber_ts_FiberError_63_2b874eed5f = _Cell(value_34, True)
        state._global_roots.append(state.global_vendor_cordis_src_fiber_ts_FiberError_63_2b874eed5f)
        value_35 = _roots.keep(None)
        state.global_vendor_cordis_src_fiber_ts_INACTIVE_6974_26baace0fb = _Cell(value_35, True)
        state._global_roots.append(state.global_vendor_cordis_src_fiber_ts_INACTIVE_6974_26baace0fb)
        value_36 = _roots.keep(None)
        state.global_vendor_cordis_src_fiber_ts_Fiber_7216____ba61acbb0e = _Cell(value_36, True)
        state._global_roots.append(state.global_vendor_cordis_src_fiber_ts_Fiber_7216____ba61acbb0e)
        value_37 = _roots.keep(None)
        state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9 = _Cell(value_37, True)
        state._global_roots.append(state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9)
        value_38 = _roots.keep(None)
        state.global_vendor_cordis_src_fiber_ts__initializati_2a95256698 = _Cell(value_38, True)
        state._global_roots.append(state.global_vendor_cordis_src_fiber_ts__initializati_2a95256698)
        value_39 = _roots.keep(None)
        state.global_vendor_cordis_src_events_ts_EventsServic_a9c8fc015a = _Cell(value_39, True)
        state._global_roots.append(state.global_vendor_cordis_src_events_ts_EventsServic_a9c8fc015a)
        value_40 = _roots.keep(None)
        state.global_vendor_cordis_src_events_ts_t2p_module_r_3ff1802b16 = _Cell(value_40, True)
        state._global_roots.append(state.global_vendor_cordis_src_events_ts_t2p_module_r_3ff1802b16)
        value_41 = _roots.keep(None)
        state.global_vendor_cordis_src_events_ts__initializat_88cac98d7f = _Cell(value_41, True)
        state._global_roots.append(state.global_vendor_cordis_src_events_ts__initializat_88cac98d7f)
        value_42 = _roots.keep(None)
        state.global_vendor_cordis_src_reflect_ts_RESERVED_WO_67076d79f3 = _Cell(value_42, True)
        state._global_roots.append(state.global_vendor_cordis_src_reflect_ts_RESERVED_WO_67076d79f3)
        value_43 = _roots.keep(None)
        state.global_vendor_cordis_src_reflect_ts_NamespaceHa_b9c0c29c43 = _Cell(value_43, True)
        state._global_roots.append(state.global_vendor_cordis_src_reflect_ts_NamespaceHa_b9c0c29c43)
        value_44 = _roots.keep(None)
        state.global_vendor_cordis_src_reflect_ts_ReflectServ_4822bc7caa = _Cell(value_44, True)
        state._global_roots.append(state.global_vendor_cordis_src_reflect_ts_ReflectServ_4822bc7caa)
        value_45 = _roots.keep(None)
        state.global_vendor_cordis_src_reflect_ts_t2p_module__b1f2e03062 = _Cell(value_45, True)
        state._global_roots.append(state.global_vendor_cordis_src_reflect_ts_t2p_module__b1f2e03062)
        value_46 = _roots.keep(None)
        state.global_vendor_cordis_src_reflect_ts__initializa_d20aa8458b = _Cell(value_46, True)
        state._global_roots.append(state.global_vendor_cordis_src_reflect_ts__initializa_d20aa8458b)
        value_47 = _roots.keep(None)
        state.global_vendor_cordis_src_service_ts_Service_498_0ed31409b8 = _Cell(value_47, True)
        state._global_roots.append(state.global_vendor_cordis_src_service_ts_Service_498_0ed31409b8)
        value_48 = _roots.keep(None)
        state.global_vendor_cordis_src_service_ts_t2p_module__959d936dbe = _Cell(value_48, True)
        state._global_roots.append(state.global_vendor_cordis_src_service_ts_t2p_module__959d936dbe)
        value_49 = _roots.keep(None)
        state.global_vendor_cordis_src_service_ts__initializa_cc8ae6aa57 = _Cell(value_49, True)
        state._global_roots.append(state.global_vendor_cordis_src_service_ts__initializa_cc8ae6aa57)
        value_50 = _roots.keep(None)
        state.global_vendor_cordis_src_logger_ts_defaultForma_cfbddf59f9 = _Cell(value_50, True)
        state._global_roots.append(state.global_vendor_cordis_src_logger_ts_defaultForma_cfbddf59f9)
        value_51 = _roots.keep(None)
        state.global_vendor_cordis_src_logger_ts_Logger_2532__5d7658f5c6 = _Cell(value_51, True)
        state._global_roots.append(state.global_vendor_cordis_src_logger_ts_Logger_2532__5d7658f5c6)
        value_52 = _roots.keep(None)
        state.global_vendor_cordis_src_logger_ts_c16_5572____7a17683b34 = _Cell(value_52, True)
        state._global_roots.append(state.global_vendor_cordis_src_logger_ts_c16_5572____7a17683b34)
        value_53 = _roots.keep(None)
        state.global_vendor_cordis_src_logger_ts_c256_5679____35e8d341b7 = _Cell(value_53, True)
        state._global_roots.append(state.global_vendor_cordis_src_logger_ts_c256_5679____35e8d341b7)
        value_54 = _roots.keep(None)
        state.global_vendor_cordis_src_logger_ts_LoggerServic_271afdca43 = _Cell(value_54, True)
        state._global_roots.append(state.global_vendor_cordis_src_logger_ts_LoggerServic_271afdca43)
        value_55 = _roots.keep(None)
        state.global_vendor_cordis_src_logger_ts_t2p_module_r_93d1a98cae = _Cell(value_55, True)
        state._global_roots.append(state.global_vendor_cordis_src_logger_ts_t2p_module_r_93d1a98cae)
        value_56 = _roots.keep(None)
        state.global_vendor_cordis_src_logger_ts__initializat_5c36df94dc = _Cell(value_56, True)
        state._global_roots.append(state.global_vendor_cordis_src_logger_ts__initializat_5c36df94dc)
        value_57 = _roots.keep(None)
        state.global_vendor_cordis_src_registry_ts_RegistrySe_38665c8c82 = _Cell(value_57, True)
        state._global_roots.append(state.global_vendor_cordis_src_registry_ts_RegistrySe_38665c8c82)
        value_58 = _roots.keep(None)
        state.global_vendor_cordis_src_registry_ts_t2p_module_8ac6f7519d = _Cell(value_58, True)
        state._global_roots.append(state.global_vendor_cordis_src_registry_ts_t2p_module_8ac6f7519d)
        value_59 = _roots.keep(None)
        state.global_vendor_cordis_src_registry_ts__initializ_f6f2fd7e74 = _Cell(value_59, True)
        state._global_roots.append(state.global_vendor_cordis_src_registry_ts__initializ_f6f2fd7e74)
        value_60 = _roots.keep(None)
        state.global_vendor_cordis_src_context_ts_Context_224_4026dc848b = _Cell(value_60, True)
        state._global_roots.append(state.global_vendor_cordis_src_context_ts_Context_224_4026dc848b)
        value_61 = _roots.keep(None)
        state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9 = _Cell(value_61, True)
        state._global_roots.append(state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9)
        value_62 = _roots.keep(None)
        state.global_vendor_cordis_src_context_ts__initializa_3e99ff9f38 = _Cell(value_62, True)
        state._global_roots.append(state.global_vendor_cordis_src_context_ts__initializa_3e99ff9f38)
        value_63 = _roots.keep(None)
        state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664 = _Cell(value_63, True)
        state._global_roots.append(state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664)
        value_64 = _roots.keep(None)
        state.global_vendor_cordis_src_index_ts__initializati_6aff02b1a7 = _Cell(value_64, True)
        state._global_roots.append(state.global_vendor_cordis_src_index_ts__initializati_6aff02b1a7)
        value_65 = _roots.keep(None)
        state.global_apps_web_src_node_module_stub_ts_createR_28c7e65ccc = _Cell(value_65, True)
        state._global_roots.append(state.global_apps_web_src_node_module_stub_ts_createR_28c7e65ccc)
        value_66 = _roots.keep(None)
        state.global_apps_web_src_node_module_stub_ts_t2p_mod_23aab808b9 = _Cell(value_66, True)
        state._global_roots.append(state.global_apps_web_src_node_module_stub_ts_t2p_mod_23aab808b9)
        value_67 = _roots.keep(None)
        state.global_apps_web_src_node_module_stub_ts__initia_67d73c2cb9 = _Cell(value_67, True)
        state._global_roots.append(state.global_apps_web_src_node_module_stub_ts__initia_67d73c2cb9)
        value_68 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global_vendor_loader_src_internal_ts_t2p_build__8b679327fa = _Cell(value_68, True)
        state._global_roots.append(state.global_vendor_loader_src_internal_ts_t2p_build__8b679327fa)
        value_69 = _roots.keep(None)
        state.global_vendor_loader_src_internal_ts_ModuleLoad_cff1e4d5cd = _Cell(value_69, True)
        state._global_roots.append(state.global_vendor_loader_src_internal_ts_ModuleLoad_cff1e4d5cd)
        value_70 = _roots.keep(None)
        state.global_vendor_loader_src_internal_ts_t2p_module_10cf879f25 = _Cell(value_70, True)
        state._global_roots.append(state.global_vendor_loader_src_internal_ts_t2p_module_10cf879f25)
        value_71 = _roots.keep(None)
        state.global_vendor_loader_src_internal_ts__initializ_53dbb05600 = _Cell(value_71, True)
        state._global_roots.append(state.global_vendor_loader_src_internal_ts__initializ_53dbb05600)
        value_72 = _roots.keep(None)
        state.global____vite_external_9aeb8d59b4d483ca6298e9a_0145b26966 = _Cell(value_72, True)
        state._global_roots.append(state.global____vite_external_9aeb8d59b4d483ca6298e9a_0145b26966)
        value_73 = _roots.keep(None)
        state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee = _Cell(value_73, True)
        state._global_roots.append(state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee)
        value_74 = _roots.keep(None)
        state.global____vite_external_9aeb8d59b4d483ca6298e9a_830b66a5cd = _Cell(value_74, True)
        state._global_roots.append(state.global____vite_external_9aeb8d59b4d483ca6298e9a_830b66a5cd)
        value_75 = _roots.keep(None)
        state.global_vendor_loader_src_config_utils_ts_evalua_21dd96e062 = _Cell(value_75, True)
        state._global_roots.append(state.global_vendor_loader_src_config_utils_ts_evalua_21dd96e062)
        value_76 = _roots.keep(None)
        state.global_vendor_loader_src_config_utils_ts_EntryV_d0d4ce3b22 = _Cell(value_76, True)
        state._global_roots.append(state.global_vendor_loader_src_config_utils_ts_EntryV_d0d4ce3b22)
        value_77 = _roots.keep(None)
        state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7 = _Cell(value_77, True)
        state._global_roots.append(state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7)
        value_78 = _roots.keep(None)
        state.global_vendor_loader_src_config_utils_ts__initi_8ba55d9f29 = _Cell(value_78, True)
        state._global_roots.append(state.global_vendor_loader_src_config_utils_ts__initi_8ba55d9f29)
        value_79 = _roots.keep(None)
        state.global_vendor_loader_src_config_group_ts_EntryG_883dcd0bdc = _Cell(value_79, True)
        state._global_roots.append(state.global_vendor_loader_src_config_group_ts_EntryG_883dcd0bdc)
        value_80 = _roots.keep(None)
        state.global_vendor_loader_src_config_group_ts_Group__5db8eb8afe = _Cell(value_80, True)
        state._global_roots.append(state.global_vendor_loader_src_config_group_ts_Group__5db8eb8afe)
        value_81 = _roots.keep(None)
        state.global_vendor_loader_src_config_group_ts_t2p_mo_0841963b7c = _Cell(value_81, True)
        state._global_roots.append(state.global_vendor_loader_src_config_group_ts_t2p_mo_0841963b7c)
        value_82 = _roots.keep(None)
        state.global_vendor_loader_src_config_group_ts__initi_649194291b = _Cell(value_82, True)
        state._global_roots.append(state.global_vendor_loader_src_config_group_ts__initi_649194291b)
        value_83 = _roots.keep(None)
        state.global_vendor_loader_src_resolve_ts_HELPER_FILE_e530b8246e = _Cell(value_83, True)
        state._global_roots.append(state.global_vendor_loader_src_resolve_ts_HELPER_FILE_e530b8246e)
        value_84 = _roots.keep(None)
        state.global_vendor_loader_src_resolve_ts_cache_868___12981c984a = _Cell(value_84, True)
        state._global_roots.append(state.global_vendor_loader_src_resolve_ts_cache_868___12981c984a)
        value_85 = _roots.keep(None)
        state.global_vendor_loader_src_resolve_ts_RENAME_RETR_5b984a2e08 = _Cell(value_85, True)
        state._global_roots.append(state.global_vendor_loader_src_resolve_ts_RENAME_RETR_5b984a2e08)
        value_86 = _roots.keep(None)
        state.global_vendor_loader_src_resolve_ts_RENAME_BACK_387258543d = _Cell(value_86, True)
        state._global_roots.append(state.global_vendor_loader_src_resolve_ts_RENAME_BACK_387258543d)
        value_87 = _roots.keep(None)
        state.global_vendor_loader_src_resolve_ts_t2p_module__b8311084c8 = _Cell(value_87, True)
        state._global_roots.append(state.global_vendor_loader_src_resolve_ts_t2p_module__b8311084c8)
        value_88 = _roots.keep(None)
        state.global_vendor_loader_src_resolve_ts__initializa_5efcae111a = _Cell(value_88, True)
        state._global_roots.append(state.global_vendor_loader_src_resolve_ts__initializa_5efcae111a)
        value_89 = _roots.keep(None)
        state.global_vendor_loader_src_config_tree_ts_driveLe_7b0bf06918 = _Cell(value_89, True)
        state._global_roots.append(state.global_vendor_loader_src_config_tree_ts_driveLe_7b0bf06918)
        value_90 = _roots.keep(None)
        state.global_vendor_loader_src_config_tree_ts_ModuleN_e331663224 = _Cell(value_90, True)
        state._global_roots.append(state.global_vendor_loader_src_config_tree_ts_ModuleN_e331663224)
        value_91 = _roots.keep(None)
        state.global_vendor_loader_src_config_tree_ts_EntryTr_9c76d05a2c = _Cell(value_91, True)
        state._global_roots.append(state.global_vendor_loader_src_config_tree_ts_EntryTr_9c76d05a2c)
        value_92 = _roots.keep(None)
        state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360 = _Cell(value_92, True)
        state._global_roots.append(state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360)
        value_93 = _roots.keep(None)
        state.global_vendor_loader_src_config_tree_ts__initia_aba8e900c3 = _Cell(value_93, True)
        state._global_roots.append(state.global_vendor_loader_src_config_tree_ts__initia_aba8e900c3)
        value_94 = _roots.keep(None)
        state.global_vendor_loader_src_config_diff_ts_t2p_mod_9a546c0f71 = _Cell(value_94, True)
        state._global_roots.append(state.global_vendor_loader_src_config_diff_ts_t2p_mod_9a546c0f71)
        value_95 = _roots.keep(None)
        state.global_vendor_loader_src_config_diff_ts__initia_531808a507 = _Cell(value_95, True)
        state._global_roots.append(state.global_vendor_loader_src_config_diff_ts__initia_531808a507)
        value_96 = _roots.keep(None)
        state.global_vendor_loader_src_config_entry_ts_Entry__e5ad9c4023 = _Cell(value_96, True)
        state._global_roots.append(state.global_vendor_loader_src_config_entry_ts_Entry__e5ad9c4023)
        value_97 = _roots.keep(None)
        state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b = _Cell(value_97, True)
        state._global_roots.append(state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b)
        value_98 = _roots.keep(None)
        state.global_vendor_loader_src_config_entry_ts__initi_11055954db = _Cell(value_98, True)
        state._global_roots.append(state.global_vendor_loader_src_config_entry_ts__initi_11055954db)
        value_99 = _roots.keep(None)
        state.global_vendor_loader_src_config_isolate_ts_Real_6cb79bc621 = _Cell(value_99, True)
        state._global_roots.append(state.global_vendor_loader_src_config_isolate_ts_Real_6cb79bc621)
        value_100 = _roots.keep(None)
        state.global_vendor_loader_src_config_isolate_ts_Loca_8b43938347 = _Cell(value_100, True)
        state._global_roots.append(state.global_vendor_loader_src_config_isolate_ts_Loca_8b43938347)
        value_101 = _roots.keep(None)
        state.global_vendor_loader_src_config_isolate_ts_Glob_449e5b0809 = _Cell(value_101, True)
        state._global_roots.append(state.global_vendor_loader_src_config_isolate_ts_Glob_449e5b0809)
        value_102 = _roots.keep(None)
        state.global_vendor_loader_src_config_isolate_ts_t2p__31e2430248 = _Cell(value_102, True)
        state._global_roots.append(state.global_vendor_loader_src_config_isolate_ts_t2p__31e2430248)
        value_103 = _roots.keep(None)
        state.global_vendor_loader_src_config_isolate_ts__ini_35ecf5a03f = _Cell(value_103, True)
        state._global_roots.append(state.global_vendor_loader_src_config_isolate_ts__ini_35ecf5a03f)
        value_104 = _roots.keep(None)
        state.global_vendor_loader_src_index_ts_Loader_2737___21c8043d1d = _Cell(value_104, True)
        state._global_roots.append(state.global_vendor_loader_src_index_ts_Loader_2737___21c8043d1d)
        value_105 = _roots.keep(None)
        state.global_vendor_loader_src_index_ts_t2p_default_e_dda9349721 = _Cell(value_105, True)
        state._global_roots.append(state.global_vendor_loader_src_index_ts_t2p_default_e_dda9349721)
        value_106 = _roots.keep(None)
        state.global_vendor_loader_src_index_ts_t2p_module_re_416afaca93 = _Cell(value_106, True)
        state._global_roots.append(state.global_vendor_loader_src_index_ts_t2p_module_re_416afaca93)
        value_107 = _roots.keep(None)
        state.global_vendor_loader_src_index_ts__initializati_0419f0c3b2 = _Cell(value_107, True)
        state._global_roots.append(state.global_vendor_loader_src_index_ts__initializati_0419f0c3b2)
        value_108 = _roots.keep(None)
        state.global_packages_client_web_src_loader_status_ts_8b7c37488d = _Cell(value_108, True)
        state._global_roots.append(state.global_packages_client_web_src_loader_status_ts_8b7c37488d)
        value_109 = _roots.keep(None)
        state.global_packages_client_web_src_loader_status_ts_99a20eb127 = _Cell(value_109, True)
        state._global_roots.append(state.global_packages_client_web_src_loader_status_ts_99a20eb127)
        value_110 = _roots.keep(None)
        state.global_packages_client_web_src_loader_status_ts_e4659bac62 = _Cell(value_110, True)
        state._global_roots.append(state.global_packages_client_web_src_loader_status_ts_e4659bac62)
        value_111 = _roots.keep(None)
        state.global_packages_client_web_src_loader_status_ts_884a72b4fd = _Cell(value_111, True)
        state._global_roots.append(state.global_packages_client_web_src_loader_status_ts_884a72b4fd)
        value_112 = _roots.keep(None)
        state.global_packages_client_web_src_boot_client_ts_r_e278dab6be = _Cell(value_112, True)
        state._global_roots.append(state.global_packages_client_web_src_boot_client_ts_r_e278dab6be)
        value_113 = _roots.keep(None)
        state.global_packages_client_web_src_boot_client_ts_t_32a2918cad = _Cell(value_113, True)
        state._global_roots.append(state.global_packages_client_web_src_boot_client_ts_t_32a2918cad)
        value_114 = _roots.keep(None)
        state.global_packages_client_web_src_boot_client_ts___6b4057fc04 = _Cell(value_114, True)
        state._global_roots.append(state.global_packages_client_web_src_boot_client_ts___6b4057fc04)
        value_115 = _roots.keep(None)
        state.global_t2p_css_a8d21e421cdf31f04e8e462c59054d88_5ceff54837 = _Cell(value_115, True)
        state._global_roots.append(state.global_t2p_css_a8d21e421cdf31f04e8e462c59054d88_5ceff54837)
        value_116 = _roots.keep(None)
        state.global_packages_client_web_src_boot_page_ts_Boo_4c57020885 = _Cell(value_116, True)
        state._global_roots.append(state.global_packages_client_web_src_boot_page_ts_Boo_4c57020885)
        value_117 = _roots.keep(None)
        state.global_packages_client_web_src_boot_page_ts_t2p_d51c61a568 = _Cell(value_117, True)
        state._global_roots.append(state.global_packages_client_web_src_boot_page_ts_t2p_d51c61a568)
        value_118 = _roots.keep(None)
        state.global_packages_client_web_src_boot_page_ts__in_8de3244aeb = _Cell(value_118, True)
        state._global_roots.append(state.global_packages_client_web_src_boot_page_ts__in_8de3244aeb)
        value_119 = _roots.keep(None)
        state.global_packages_client_web_src_mount_ts_t2p_mod_f5d82ddd96 = _Cell(value_119, True)
        state._global_roots.append(state.global_packages_client_web_src_mount_ts_t2p_mod_f5d82ddd96)
        value_120 = _roots.keep(None)
        state.global_packages_client_web_src_mount_ts__initia_330ab3fe0b = _Cell(value_120, True)
        state._global_roots.append(state.global_packages_client_web_src_mount_ts__initia_330ab3fe0b)
        value_121 = _roots.keep(None)
        state.global_packages_client_store_lib_index_js____ds_7889e99493 = _Cell(value_121, True)
        state._global_roots.append(state.global_packages_client_store_lib_index_js____ds_7889e99493)
        value_122 = _roots.keep(None)
        state.global_packages_client_store_lib_index_js_t2p_m_7d094b72ab = _Cell(value_122, True)
        state._global_roots.append(state.global_packages_client_store_lib_index_js_t2p_m_7d094b72ab)
        value_123 = _roots.keep(None)
        state.global_packages_client_store_lib_index_js__init_eb5f62b782 = _Cell(value_123, True)
        state._global_roots.append(state.global_packages_client_store_lib_index_js__init_eb5f62b782)
        value_124 = _roots.keep(None)
        state.global_packages_client_web_src_platform_ts_PLAT_ce1c69a325 = _Cell(value_124, True)
        state._global_roots.append(state.global_packages_client_web_src_platform_ts_PLAT_ce1c69a325)
        value_125 = _roots.keep(None)
        state.global_packages_client_web_src_platform_ts_STAT_b6aac517fb = _Cell(value_125, True)
        state._global_roots.append(state.global_packages_client_web_src_platform_ts_STAT_b6aac517fb)
        value_126 = _roots.keep(None)
        state.global_packages_client_web_src_platform_ts_PREL_f9b5fb20de = _Cell(value_126, True)
        state._global_roots.append(state.global_packages_client_web_src_platform_ts_PREL_f9b5fb20de)
        value_127 = _roots.keep(None)
        state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7 = _Cell(value_127, True)
        state._global_roots.append(state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7)
        value_128 = _roots.keep(None)
        state.global_packages_client_web_src_platform_ts__ini_8fd3d0cdad = _Cell(value_128, True)
        state._global_roots.append(state.global_packages_client_web_src_platform_ts__ini_8fd3d0cdad)
        value_129 = _roots.keep(None)
        state.global_packages_client_web_src_seed_ts_t2p_modu_cfb692a36b = _Cell(value_129, True)
        state._global_roots.append(state.global_packages_client_web_src_seed_ts_t2p_modu_cfb692a36b)
        value_130 = _roots.keep(None)
        state.global_packages_client_web_src_seed_ts__initial_4f04730439 = _Cell(value_130, True)
        state._global_roots.append(state.global_packages_client_web_src_seed_ts__initial_4f04730439)
        value_131 = _roots.keep(None)
        state.global_packages_client_web_src_window_drag_regi_ec9b50165a = _Cell(value_131, True)
        state._global_roots.append(state.global_packages_client_web_src_window_drag_regi_ec9b50165a)
        value_132 = _roots.keep(None)
        state.global_packages_client_web_src_window_drag_regi_2954ff1ddc = _Cell(value_132, True)
        state._global_roots.append(state.global_packages_client_web_src_window_drag_regi_2954ff1ddc)
        value_133 = _roots.keep(None)
        state.global_packages_client_web_src_window_drag_regi_98c8ef3e4d = _Cell(value_133, True)
        state._global_roots.append(state.global_packages_client_web_src_window_drag_regi_98c8ef3e4d)
        value_134 = _roots.keep(None)
        state.global_packages_client_web_src_window_drag_regi_bba796d2d1 = _Cell(value_134, True)
        state._global_roots.append(state.global_packages_client_web_src_window_drag_regi_bba796d2d1)
        value_135 = _roots.keep(None)
        state.global_packages_client_web_src_window_drag_regi_63e4c2e990 = _Cell(value_135, True)
        state._global_roots.append(state.global_packages_client_web_src_window_drag_regi_63e4c2e990)
        value_136 = _roots.keep(None)
        state.global_packages_client_web_src_window_drag_reca_5218dbbd3f = _Cell(value_136, True)
        state._global_roots.append(state.global_packages_client_web_src_window_drag_reca_5218dbbd3f)
        value_137 = _roots.keep(None)
        state.global_packages_client_web_src_window_drag_reca_65846aa729 = _Cell(value_137, True)
        state._global_roots.append(state.global_packages_client_web_src_window_drag_reca_65846aa729)
        value_138 = _roots.keep(None)
        state.global_packages_client_web_src_window_drag_reca_49b7c10b36 = _Cell(value_138, True)
        state._global_roots.append(state.global_packages_client_web_src_window_drag_reca_49b7c10b36)
        value_139 = _roots.keep(None)
        state.global_packages_client_web_src_window_drag_reca_e7ab97e7f0 = _Cell(value_139, True)
        state._global_roots.append(state.global_packages_client_web_src_window_drag_reca_e7ab97e7f0)
        value_140 = _roots.keep(None)
        state.global_packages_client_web_src_window_drag_reca_422f0d600d = _Cell(value_140, True)
        state._global_roots.append(state.global_packages_client_web_src_window_drag_reca_422f0d600d)
        value_141 = _roots.keep(None)
        state.global_t2p_css_a545fecbb1190187e7f1312ed7fa60bb_e81ca4d834 = _Cell(value_141, True)
        state._global_roots.append(state.global_t2p_css_a545fecbb1190187e7f1312ed7fa60bb_e81ca4d834)
        value_142 = _roots.keep(None)
        state.global_packages_client_web_src_boot_ts_AppWebEn_b559bfdf3b = _Cell(value_142, True)
        state._global_roots.append(state.global_packages_client_web_src_boot_ts_AppWebEn_b559bfdf3b)
        value_143 = _roots.keep(None)
        state.global_packages_client_web_src_boot_ts_t2p_modu_3733135614 = _Cell(value_143, True)
        state._global_roots.append(state.global_packages_client_web_src_boot_ts_t2p_modu_3733135614)
        value_144 = _roots.keep(None)
        state.global_packages_client_web_src_boot_ts__initial_71e0044d39 = _Cell(value_144, True)
        state._global_roots.append(state.global_packages_client_web_src_boot_ts__initial_71e0044d39)
        value_145 = _roots.keep(None)
        state.global_packages_client_web_src_apply_injections_0e4f76a84a = _Cell(value_145, True)
        state._global_roots.append(state.global_packages_client_web_src_apply_injections_0e4f76a84a)
        value_146 = _roots.keep(None)
        state.global_packages_client_web_src_apply_injections_f04fb3d8d5 = _Cell(value_146, True)
        state._global_roots.append(state.global_packages_client_web_src_apply_injections_f04fb3d8d5)
        value_147 = _roots.keep(None)
        state.global_packages_client_web_src_index_ts_t2p_mod_89edb2e9f0 = _Cell(value_147, True)
        state._global_roots.append(state.global_packages_client_web_src_index_ts_t2p_mod_89edb2e9f0)
        value_148 = _roots.keep(None)
        state.global_packages_client_web_src_index_ts__initia_06c4ef9e7e = _Cell(value_148, True)
        state._global_roots.append(state.global_packages_client_web_src_index_ts__initia_06c4ef9e7e)
        value_149 = _roots.keep(None)
        state.global_boot_0_script_mjs_t2p_module_record____49802d15f5 = _Cell(value_149, True)
        state._global_roots.append(state.global_boot_0_script_mjs_t2p_module_record____49802d15f5)
        value_150 = _roots.keep(None)
        state.global_boot_0_script_mjs__initialization_cell___052f118bec = _Cell(value_150, True)
        state._global_roots.append(state.global_boot_0_script_mjs__initialization_cell___052f118bec)
        value_151 = _roots.keep(None)
        state.global_boot_1_script_src_mjs_t2p_module_record__9ead9488b2 = _Cell(value_151, True)
        state._global_roots.append(state.global_boot_1_script_src_mjs_t2p_module_record__9ead9488b2)
        value_152 = _roots.keep(None)
        state.global_boot_1_script_src_mjs__initialization_ce_078696c4fd = _Cell(value_152, True)
        state._global_roots.append(state.global_boot_1_script_src_mjs__initialization_ce_078696c4fd)
        value_153 = _roots.keep(None)
        state.global_boot_2_global_mjs_t2p_module_record____c63ab7a6f5 = _Cell(value_153, True)
        state._global_roots.append(state.global_boot_2_global_mjs_t2p_module_record____c63ab7a6f5)
        value_154 = _roots.keep(None)
        state.global_boot_2_global_mjs__initialization_cell___9e236bb6c6 = _Cell(value_154, True)
        state._global_roots.append(state.global_boot_2_global_mjs__initialization_cell___9e236bb6c6)
        value_155 = _roots.keep(None)
        state.global_boot_3_theme_mjs_t2p_module_record____b70b57dd38 = _Cell(value_155, True)
        state._global_roots.append(state.global_boot_3_theme_mjs_t2p_module_record____b70b57dd38)
        value_156 = _roots.keep(None)
        state.global_boot_3_theme_mjs__initialization_cell____f42a73d236 = _Cell(value_156, True)
        state._global_roots.append(state.global_boot_3_theme_mjs__initialization_cell____f42a73d236)
        value_157 = _roots.keep(None)
        state.global_boot_4_ready_mjs_t2p_module_record____d43407b8c1 = _Cell(value_157, True)
        state._global_roots.append(state.global_boot_4_ready_mjs_t2p_module_record____d43407b8c1)
        value_158 = _roots.keep(None)
        state.global_boot_4_ready_mjs__initialization_cell____9af91aae0f = _Cell(value_158, True)
        state._global_roots.append(state.global_boot_4_ready_mjs__initialization_cell____9af91aae0f)
        value_159 = _roots.keep(None)
        state.global_resource_0_mjs_t2p_module_record____0362386b04 = _Cell(value_159, True)
        state._global_roots.append(state.global_resource_0_mjs_t2p_module_record____0362386b04)
        value_160 = _roots.keep(None)
        state.global_resource_0_mjs__initialization_cell_____efa7661cbf = _Cell(value_160, True)
        state._global_roots.append(state.global_resource_0_mjs__initialization_cell_____efa7661cbf)
        value_161 = _roots.keep(None)
        state.global_chunk_react_dom_client_mjs_t2p_module_re_9500d5cf32 = _Cell(value_161, True)
        state._global_roots.append(state.global_chunk_react_dom_client_mjs_t2p_module_re_9500d5cf32)
        value_162 = _roots.keep(None)
        state.global_chunk_react_dom_client_mjs__initializati_3a398e7f24 = _Cell(value_162, True)
        state._global_roots.append(state.global_chunk_react_dom_client_mjs__initializati_3a398e7f24)
        value_163 = _roots.keep(None)
        state.global_chunk_react_dom_mjs_t2p_module_record____3258dc0eec = _Cell(value_163, True)
        state._global_roots.append(state.global_chunk_react_dom_mjs_t2p_module_record____3258dc0eec)
        value_164 = _roots.keep(None)
        state.global_chunk_react_dom_mjs__initialization_cell_f59f9dcb4f = _Cell(value_164, True)
        state._global_roots.append(state.global_chunk_react_dom_mjs__initialization_cell_f59f9dcb4f)
        value_165 = _roots.keep(None)
        state.global_chunk_react_jsx_runtime_mjs_t2p_module_r_fc30033395 = _Cell(value_165, True)
        state._global_roots.append(state.global_chunk_react_jsx_runtime_mjs_t2p_module_r_fc30033395)
        value_166 = _roots.keep(None)
        state.global_chunk_react_jsx_runtime_mjs__initializat_f1d613dcef = _Cell(value_166, True)
        state._global_roots.append(state.global_chunk_react_jsx_runtime_mjs__initializat_f1d613dcef)
        value_167 = _roots.keep(None)
        state.global_chunk_react_virtual_mjs_t2p_module_recor_3eebd3e669 = _Cell(value_167, True)
        state._global_roots.append(state.global_chunk_react_virtual_mjs_t2p_module_recor_3eebd3e669)
        value_168 = _roots.keep(None)
        state.global_chunk_react_virtual_mjs__initialization__ff965caf2f = _Cell(value_168, True)
        state._global_roots.append(state.global_chunk_react_virtual_mjs__initialization__ff965caf2f)
        value_169 = _roots.keep(None)
        state.global_chunk_react_mjs_t2p_module_record____d611a4b3b8 = _Cell(value_169, True)
        state._global_roots.append(state.global_chunk_react_mjs_t2p_module_record____d611a4b3b8)
        value_170 = _roots.keep(None)
        state.global_chunk_react_mjs__initialization_cell_____64220df76c = _Cell(value_170, True)
        state._global_roots.append(state.global_chunk_react_mjs__initialization_cell_____64220df76c)
        value_171 = _roots.keep(None)
        state.global_chunk_rolldown_runtime_mjs_t2p_module_re_6a8e582557 = _Cell(value_171, True)
        state._global_roots.append(state.global_chunk_rolldown_runtime_mjs_t2p_module_re_6a8e582557)
        value_172 = _roots.keep(None)
        state.global_chunk_rolldown_runtime_mjs__initializati_208e4594d6 = _Cell(value_172, True)
        state._global_roots.append(state.global_chunk_rolldown_runtime_mjs__initializati_208e4594d6)
        value_173 = _roots.keep(None)
        state.global_apps_web_src_main_ts_desktop_389____5f6ca0c983 = _Cell(value_173, True)
        state._global_roots.append(state.global_apps_web_src_main_ts_desktop_389____5f6ca0c983)
        value_174 = _roots.keep(None)
        state.global_apps_web_src_main_ts_reportFailure_454___1c95c2187f = _Cell(value_174, True)
        state._global_roots.append(state.global_apps_web_src_main_ts_reportFailure_454___1c95c2187f)
        value_175 = _roots.keep(None)
        state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7 = _Cell(value_175, True)
        state._global_roots.append(state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7)
        value_176 = _roots.keep(None)
        state.global_apps_web_src_main_ts__initialization_cel_f4cf18fbb3 = _Cell(value_176, True)
        state._global_roots.append(state.global_apps_web_src_main_ts__initialization_cel_f4cf18fbb3)
        value_177 = _roots.keep(None)
        state.global_browser_replay_driver__startup__initiali_d7bb474231 = _Cell(value_177, True)
        state._global_roots.append(state.global_browser_replay_driver__startup__initiali_d7bb474231)
        value_178 = unit_2f2a7beecd57.fn_t2p_css_0439a89342baa3499ff3c3c1140a4d31_c8fc473ab9(state)
        _roots.operands[-1].append(value_178)
        state.global_t2p_css_0439a89342baa3499ff3c3c1140a4d31_7a8ff1e612.value = value_178
        value_179 = unit_dbeee1d3e2c3.fn_vendor_cosmokit_src_misc_ts_t2p_module_r_0c07cd7ae9(state)
        _roots.operands[-1].append(value_179)
        state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062.value = value_179
        value_180 = unit_dbeee1d3e2c3.fn_vendor_cosmokit_src_misc_ts__initializat_23298db1fc(state)
        state.global_vendor_cosmokit_src_misc_ts__initializat_8202e62dcf.value = value_180
        value_181 = unit_29f6652d3145.fn_vendor_cosmokit_src_array_ts_t2p_module__ccbaf39a08(state)
        _roots.operands[-1].append(value_181)
        state.global_vendor_cosmokit_src_array_ts_t2p_module__2a183490bd.value = value_181
        value_182 = unit_29f6652d3145.fn_vendor_cosmokit_src_array_ts__initializa_e9691d09bb(state)
        state.global_vendor_cosmokit_src_array_ts__initializa_6230a82abf.value = value_182
        value_183 = unit_5d9771473774.fn_vendor_cosmokit_src_volatile_ts_write_86_7461910ac5(state)
        _roots.operands[-1].append(value_183)
        state.global_vendor_cosmokit_src_volatile_ts_write_86_e79a749284.value = value_183
        value_184 = unit_5d9771473774.fn_vendor_cosmokit_src_volatile_ts_t2p_modu_e9f5c8fc1f(state)
        _roots.operands[-1].append(value_184)
        state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137.value = value_184
        value_185 = unit_5d9771473774.fn_vendor_cosmokit_src_volatile_ts__initial_2a303eb404(state)
        state.global_vendor_cosmokit_src_volatile_ts__initial_a1413fc90f.value = value_185
        value_186 = unit_968afcee9ac7.fn_vendor_cosmokit_src_types_ts_Binary_1319_5dc28b2ced(state)
        _roots.operands[-1].append(value_186)
        state.global_vendor_cosmokit_src_types_ts_Binary_1319_f32c0eee78.value = value_186
        value_187 = unit_cf49a410868e.fn_vendor_cosmokit_src_types_ts_base64ToArr_1cf5f95298(state)
        _roots.operands[-1].append(value_187)
        state.global_vendor_cosmokit_src_types_ts_base64ToArr_d3099c0403.value = value_187
        value_188 = unit_51791948b70b.fn_vendor_cosmokit_src_types_ts_arrayBuffer_98d1072747(state)
        _roots.operands[-1].append(value_188)
        state.global_vendor_cosmokit_src_types_ts_arrayBuffer_b4ee1204e4.value = value_188
        value_189 = unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_hexToArrayB_e8ac6fd140(state)
        _roots.operands[-1].append(value_189)
        state.global_vendor_cosmokit_src_types_ts_hexToArrayB_0a8fb61ef6.value = value_189
        value_190 = unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_arrayBuffer_a55e9dc637(state)
        _roots.operands[-1].append(value_190)
        state.global_vendor_cosmokit_src_types_ts_arrayBuffer_96d78f8535.value = value_190
        value_191 = unit_963808828b0a.fn_vendor_cosmokit_src_types_ts_t2p_module__dd37c65185(state)
        _roots.operands[-1].append(value_191)
        state.global_vendor_cosmokit_src_types_ts_t2p_module__99ef1c9c91.value = value_191
        value_192 = unit_609d2319c44d.fn_vendor_cosmokit_src_types_ts__initializa_fe8c4ed293(state)
        state.global_vendor_cosmokit_src_types_ts__initializa_e7bafaa0f8.value = value_192
        value_193 = unit_c29ca5dca329.fn_vendor_cosmokit_src_string_ts_camelize_1_77d97d85bd(state)
        _roots.operands[-1].append(value_193)
        state.global_vendor_cosmokit_src_string_ts_camelize_1_8c52325fff.value = value_193
        value_194 = unit_c29ca5dca329.fn_vendor_cosmokit_src_string_ts_hyphenate__6e5c3e473a(state)
        _roots.operands[-1].append(value_194)
        state.global_vendor_cosmokit_src_string_ts_hyphenate__23a0a28380.value = value_194
        value_195 = unit_c29ca5dca329.fn_vendor_cosmokit_src_string_ts_t2p_module_a95db4b7a8(state)
        _roots.operands[-1].append(value_195)
        state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7.value = value_195
        value_196 = unit_c29ca5dca329.fn_vendor_cosmokit_src_string_ts__initializ_4abd2c5589(state)
        state.global_vendor_cosmokit_src_string_ts__initializ_fb378d43d1.value = value_196
        value_197 = unit_6c5b35cf2654.fn_vendor_cosmokit_src_time_ts_Time_76___in_0e3aee2928(state)
        _roots.operands[-1].append(value_197)
        state.global_vendor_cosmokit_src_time_ts_Time_76____824ce94807.value = value_197
        value_198 = unit_6c5b35cf2654.fn_vendor_cosmokit_src_time_ts_t2p_module_r_9b0efe8bfa(state)
        _roots.operands[-1].append(value_198)
        state.global_vendor_cosmokit_src_time_ts_t2p_module_r_5de8b3c7ad.value = value_198
        value_199 = unit_6c5b35cf2654.fn_vendor_cosmokit_src_time_ts__initializat_226e0f0fad(state)
        state.global_vendor_cosmokit_src_time_ts__initializat_8515b8bea4.value = value_199
        value_200 = unit_5eff9a3dc39c.fn_vendor_cosmokit_src_index_ts_t2p_module__b3fc30ae06(state)
        _roots.operands[-1].append(value_200)
        state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.value = value_200
        value_201 = unit_5eff9a3dc39c.fn_vendor_cosmokit_src_index_ts__initializa_53279feae0(state)
        state.global_vendor_cosmokit_src_index_ts__initializa_bedc4a3303.value = value_201
        value_202 = unit_ada3219970d7.fn_vendor_cordis_src_utils_ts_DisposableLis_47a7efba0b(state)
        _roots.operands[-1].append(value_202)
        state.global_vendor_cordis_src_utils_ts_DisposableLis_39fe568ea7.value = value_202
        value_203 = unit_8280125bd534.fn_vendor_cordis_src_utils_ts_symbols_1175__430d00088c(state)
        _roots.operands[-1].append(value_203)
        state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a.value = value_203
        value_204 = unit_b350aa6fa179.fn_vendor_cordis_src_utils_ts_GeneratorFunc_eba954ad89(state)
        _roots.operands[-1].append(value_204)
        state.global_vendor_cordis_src_utils_ts_GeneratorFunc_9f15a4c321.value = value_204
        value_205 = unit_e747652a7159.fn_vendor_cordis_src_utils_ts_AsyncGenerato_8056fd8a88(state)
        _roots.operands[-1].append(value_205)
        state.global_vendor_cordis_src_utils_ts_AsyncGenerato_56857a01f8.value = value_205
        value_206 = unit_c3c968ffd7f3.fn_vendor_cordis_src_utils_ts_t2p_module_re_e1e400bdca(state)
        _roots.operands[-1].append(value_206)
        state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.value = value_206
        value_207 = unit_80b983c76c91.fn_vendor_cordis_src_utils_ts__initializati_1b9f95ca79(state)
        state.global_vendor_cordis_src_utils_ts__initializati_bdcbb11797.value = value_207
        value_208 = unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_kValidationEr_8630894ab3(state)
        _roots.operands[-1].append(value_208)
        state.global_vendor_cordis_src_fiber_ts_kValidationEr_f38983d647.value = value_208
        value_209 = unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_ValidationErr_21269c1f69(state)
        _roots.operands[-1].append(value_209)
        state.global_vendor_cordis_src_fiber_ts_ValidationErr_64ec992c04.value = value_209
        value_210 = unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_effectInertia_4172864687(state)
        _roots.operands[-1].append(value_210)
        state.global_vendor_cordis_src_fiber_ts_effectInertia_15fe4518b4.value = value_210
        value_211 = unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_FiberError_63_be6790caed(state)
        _roots.operands[-1].append(value_211)
        state.global_vendor_cordis_src_fiber_ts_FiberError_63_2b874eed5f.value = value_211
        value_212 = unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_INACTIVE_6974_919570faae(state)
        _roots.operands[-1].append(value_212)
        state.global_vendor_cordis_src_fiber_ts_INACTIVE_6974_26baace0fb.value = value_212
        value_213 = unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_Fiber_7216____f487cc4abe(state)
        _roots.operands[-1].append(value_213)
        state.global_vendor_cordis_src_fiber_ts_Fiber_7216____ba61acbb0e.value = value_213
        value_214 = unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_module_re_5282be3b31(state)
        _roots.operands[-1].append(value_214)
        state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9.value = value_214
        value_215 = unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts__initializati_07ff3ac45c(state)
        state.global_vendor_cordis_src_fiber_ts__initializati_2a95256698.value = value_215
        value_216 = unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_EventsServic_de278f46fc(state)
        _roots.operands[-1].append(value_216)
        state.global_vendor_cordis_src_events_ts_EventsServic_a9c8fc015a.value = value_216
        value_217 = unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_module_r_0fd6541d4b(state)
        _roots.operands[-1].append(value_217)
        state.global_vendor_cordis_src_events_ts_t2p_module_r_3ff1802b16.value = value_217
        value_218 = unit_d52fb743b474.fn_vendor_cordis_src_events_ts__initializat_b5791a9ef0(state)
        state.global_vendor_cordis_src_events_ts__initializat_88cac98d7f.value = value_218
        value_219 = unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_RESERVED_WO_4e5d3f34dc(state)
        _roots.operands[-1].append(value_219)
        state.global_vendor_cordis_src_reflect_ts_RESERVED_WO_67076d79f3.value = value_219
        value_220 = unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_NamespaceHa_dc60a34193(state)
        _roots.operands[-1].append(value_220)
        state.global_vendor_cordis_src_reflect_ts_NamespaceHa_b9c0c29c43.value = value_220
        value_221 = unit_22cf4059b657.fn_vendor_cordis_src_reflect_ts_ReflectServ_320df1a538(state)
        _roots.operands[-1].append(value_221)
        state.global_vendor_cordis_src_reflect_ts_ReflectServ_4822bc7caa.value = value_221
        value_222 = unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_module__9f76f7583b(state)
        _roots.operands[-1].append(value_222)
        state.global_vendor_cordis_src_reflect_ts_t2p_module__b1f2e03062.value = value_222
        value_223 = unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts__initializa_1a8aa3ea50(state)
        state.global_vendor_cordis_src_reflect_ts__initializa_d20aa8458b.value = value_223
        value_224 = unit_129ce135bd01.fn_vendor_cordis_src_service_ts_Service_498_044be01ccc(state)
        _roots.operands[-1].append(value_224)
        state.global_vendor_cordis_src_service_ts_Service_498_0ed31409b8.value = value_224
        value_225 = unit_129ce135bd01.fn_vendor_cordis_src_service_ts_t2p_module__f2f4dc818c(state)
        _roots.operands[-1].append(value_225)
        state.global_vendor_cordis_src_service_ts_t2p_module__959d936dbe.value = value_225
        value_226 = unit_129ce135bd01.fn_vendor_cordis_src_service_ts__initializa_c33ef41d54(state)
        state.global_vendor_cordis_src_service_ts__initializa_cc8ae6aa57.value = value_226
        value_227 = unit_218395ffc2aa.fn_vendor_cordis_src_logger_ts_defaultForma_6309a3e230(state)
        _roots.operands[-1].append(value_227)
        state.global_vendor_cordis_src_logger_ts_defaultForma_cfbddf59f9.value = value_227
        value_228 = unit_f2361ae0656e.fn_vendor_cordis_src_logger_ts_Logger_2532__0e946a47d7(state)
        _roots.operands[-1].append(value_228)
        state.global_vendor_cordis_src_logger_ts_Logger_2532__5d7658f5c6.value = value_228
        value_229 = unit_f2361ae0656e.fn_vendor_cordis_src_logger_ts_c16_5572___i_b3a64a5eed(state)
        _roots.operands[-1].append(value_229)
        state.global_vendor_cordis_src_logger_ts_c16_5572____7a17683b34.value = value_229
        value_230 = unit_f2361ae0656e.fn_vendor_cordis_src_logger_ts_c256_5679____8628a1205b(state)
        _roots.operands[-1].append(value_230)
        state.global_vendor_cordis_src_logger_ts_c256_5679____35e8d341b7.value = value_230
        value_231 = unit_f50538ca2d77.fn_vendor_cordis_src_logger_ts_LoggerServic_c5eb15f816(state)
        _roots.operands[-1].append(value_231)
        state.global_vendor_cordis_src_logger_ts_LoggerServic_271afdca43.value = value_231
        value_232 = unit_f5cfba8240aa.fn_vendor_cordis_src_logger_ts_t2p_module_r_e29331dd28(state)
        _roots.operands[-1].append(value_232)
        state.global_vendor_cordis_src_logger_ts_t2p_module_r_93d1a98cae.value = value_232
        value_233 = unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts__initializat_fd0527ce30(state)
        state.global_vendor_cordis_src_logger_ts__initializat_5c36df94dc.value = value_233
        value_234 = unit_14789ed3641d.fn_vendor_cordis_src_registry_ts_RegistrySe_67f5d088f7(state)
        _roots.operands[-1].append(value_234)
        state.global_vendor_cordis_src_registry_ts_RegistrySe_38665c8c82.value = value_234
        value_235 = unit_14789ed3641d.fn_vendor_cordis_src_registry_ts_t2p_module_9a323f351f(state)
        _roots.operands[-1].append(value_235)
        state.global_vendor_cordis_src_registry_ts_t2p_module_8ac6f7519d.value = value_235
        value_236 = unit_14789ed3641d.fn_vendor_cordis_src_registry_ts__initializ_fc0af68ae5(state)
        state.global_vendor_cordis_src_registry_ts__initializ_f6f2fd7e74.value = value_236
        value_237 = unit_b9f644c79035.fn_vendor_cordis_src_context_ts_Context_224_74d84df973(state)
        _roots.operands[-1].append(value_237)
        state.global_vendor_cordis_src_context_ts_Context_224_4026dc848b.value = value_237
        value_238 = unit_b9f644c79035.fn_vendor_cordis_src_context_ts_t2p_module__e7c9b87943(state)
        _roots.operands[-1].append(value_238)
        state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9.value = value_238
        value_239 = unit_b9f644c79035.fn_vendor_cordis_src_context_ts__initializa_3c56ef4e4d(state)
        state.global_vendor_cordis_src_context_ts__initializa_3e99ff9f38.value = value_239
        value_240 = unit_8708833b1cd3.fn_vendor_cordis_src_index_ts_t2p_module_re_83ba319fd2(state)
        _roots.operands[-1].append(value_240)
        state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.value = value_240
        value_241 = unit_8708833b1cd3.fn_vendor_cordis_src_index_ts__initializati_5546366f00(state)
        state.global_vendor_cordis_src_index_ts__initializati_6aff02b1a7.value = value_241
        value_242 = unit_1f76fb9e9aca.fn_apps_web_src_node_module_stub_ts_createR_f79926ae99(state)
        _roots.operands[-1].append(value_242)
        state.global_apps_web_src_node_module_stub_ts_createR_28c7e65ccc.value = value_242
        value_243 = unit_1f76fb9e9aca.fn_apps_web_src_node_module_stub_ts_t2p_mod_c4f134a09a(state)
        _roots.operands[-1].append(value_243)
        state.global_apps_web_src_node_module_stub_ts_t2p_mod_23aab808b9.value = value_243
        value_244 = unit_1f76fb9e9aca.fn_apps_web_src_node_module_stub_ts__initia_aa60529699(state)
        state.global_apps_web_src_node_module_stub_ts__initia_67d73c2cb9.value = value_244
        value_245 = unit_98de00645690.fn_vendor_loader_src_internal_ts_t2p_build__eb4b72afd3(state)
        _roots.operands[-1].append(value_245)
        state.global_vendor_loader_src_internal_ts_t2p_build__8b679327fa.value = value_245
        value_246 = unit_98de00645690.fn_vendor_loader_src_internal_ts_ModuleLoad_f4e0d944ea(state)
        _roots.operands[-1].append(value_246)
        state.global_vendor_loader_src_internal_ts_ModuleLoad_cff1e4d5cd.value = value_246
        value_247 = unit_98de00645690.fn_vendor_loader_src_internal_ts_t2p_module_5e9e882bd0(state)
        _roots.operands[-1].append(value_247)
        state.global_vendor_loader_src_internal_ts_t2p_module_10cf879f25.value = value_247
        value_248 = unit_98de00645690.fn_vendor_loader_src_internal_ts__initializ_e9bdaff3a0(state)
        state.global_vendor_loader_src_internal_ts__initializ_53dbb05600.value = value_248
        value_249 = unit_fed040b8f04d.fn____vite_external_9aeb8d59b4d483ca6298e9a_5af987506d(state)
        _roots.operands[-1].append(value_249)
        state.global____vite_external_9aeb8d59b4d483ca6298e9a_0145b26966.value = value_249
        value_250 = unit_fed040b8f04d.fn____vite_external_9aeb8d59b4d483ca6298e9a_274415f941(state)
        _roots.operands[-1].append(value_250)
        state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee.value = value_250
        value_251 = unit_fed040b8f04d.fn____vite_external_9aeb8d59b4d483ca6298e9a_bd03631726(state)
        state.global____vite_external_9aeb8d59b4d483ca6298e9a_830b66a5cd.value = value_251
        value_252 = unit_f0ba9b9a908a.fn_vendor_loader_src_config_utils_ts_evalua_5a5a1988b4(state)
        _roots.operands[-1].append(value_252)
        state.global_vendor_loader_src_config_utils_ts_evalua_21dd96e062.value = value_252
        value_253 = unit_f0ba9b9a908a.fn_vendor_loader_src_config_utils_ts_EntryV_f21ae9696f(state)
        _roots.operands[-1].append(value_253)
        state.global_vendor_loader_src_config_utils_ts_EntryV_d0d4ce3b22.value = value_253
        value_254 = unit_f0ba9b9a908a.fn_vendor_loader_src_config_utils_ts_t2p_mo_54238387d9(state)
        _roots.operands[-1].append(value_254)
        state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.value = value_254
        value_255 = unit_f0ba9b9a908a.fn_vendor_loader_src_config_utils_ts__initi_3c378b34c4(state)
        state.global_vendor_loader_src_config_utils_ts__initi_8ba55d9f29.value = value_255
        value_256 = unit_d9c6204afeab.fn_vendor_loader_src_config_group_ts_EntryG_65048b2380(state)
        _roots.operands[-1].append(value_256)
        state.global_vendor_loader_src_config_group_ts_EntryG_883dcd0bdc.value = value_256
        value_257 = unit_55be0e491afa.fn_vendor_loader_src_config_group_ts_Group__009f6395d2(state)
        _roots.operands[-1].append(value_257)
        state.global_vendor_loader_src_config_group_ts_Group__5db8eb8afe.value = value_257
        value_258 = unit_259fa5880ff7.fn_vendor_loader_src_config_group_ts_t2p_mo_2ddfd5d2d7(state)
        _roots.operands[-1].append(value_258)
        state.global_vendor_loader_src_config_group_ts_t2p_mo_0841963b7c.value = value_258
        value_259 = unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts__initi_1cee57eaa4(state)
        state.global_vendor_loader_src_config_group_ts__initi_649194291b.value = value_259
        value_260 = unit_fabee925a72d.fn_vendor_loader_src_resolve_ts_HELPER_FILE_048a785a0d(state)
        _roots.operands[-1].append(value_260)
        state.global_vendor_loader_src_resolve_ts_HELPER_FILE_e530b8246e.value = value_260
        value_261 = unit_8cb2786f2d0d.fn_vendor_loader_src_resolve_ts_cache_868___b581a5efe5(state)
        _roots.operands[-1].append(value_261)
        state.global_vendor_loader_src_resolve_ts_cache_868___12981c984a.value = value_261
        value_262 = unit_09df672743ae.fn_vendor_loader_src_resolve_ts_RENAME_RETR_7edc68187b(state)
        _roots.operands[-1].append(value_262)
        state.global_vendor_loader_src_resolve_ts_RENAME_RETR_5b984a2e08.value = value_262
        value_263 = unit_50f65670d49d.fn_vendor_loader_src_resolve_ts_RENAME_BACK_811194fe9f(state)
        _roots.operands[-1].append(value_263)
        state.global_vendor_loader_src_resolve_ts_RENAME_BACK_387258543d.value = value_263
        value_264 = unit_6054ff1ac67d.fn_vendor_loader_src_resolve_ts_t2p_module__25990eeb03(state)
        _roots.operands[-1].append(value_264)
        state.global_vendor_loader_src_resolve_ts_t2p_module__b8311084c8.value = value_264
        value_265 = unit_fabee925a72d.fn_vendor_loader_src_resolve_ts__initializa_75d1c641da(state)
        state.global_vendor_loader_src_resolve_ts__initializa_5efcae111a.value = value_265
        value_266 = unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_driveLe_92f8f1c7ad(state)
        _roots.operands[-1].append(value_266)
        state.global_vendor_loader_src_config_tree_ts_driveLe_7b0bf06918.value = value_266
        value_267 = unit_940be905919c.fn_vendor_loader_src_config_tree_ts_ModuleN_4517d3c338(state)
        _roots.operands[-1].append(value_267)
        state.global_vendor_loader_src_config_tree_ts_ModuleN_e331663224.value = value_267
        value_268 = unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_EntryTr_4b253c4cda(state)
        _roots.operands[-1].append(value_268)
        state.global_vendor_loader_src_config_tree_ts_EntryTr_9c76d05a2c.value = value_268
        value_269 = unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_mod_3d2338197a(state)
        _roots.operands[-1].append(value_269)
        state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360.value = value_269
        value_270 = unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts__initia_3c4e23e9a0(state)
        state.global_vendor_loader_src_config_tree_ts__initia_aba8e900c3.value = value_270
        value_271 = unit_b6c9d80ab5be.fn_vendor_loader_src_config_diff_ts_t2p_mod_c1f27c58a7(state)
        _roots.operands[-1].append(value_271)
        state.global_vendor_loader_src_config_diff_ts_t2p_mod_9a546c0f71.value = value_271
        value_272 = unit_b6c9d80ab5be.fn_vendor_loader_src_config_diff_ts__initia_088f8939b1(state)
        state.global_vendor_loader_src_config_diff_ts__initia_531808a507.value = value_272
        value_273 = unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_Entry__8c73833f02(state)
        _roots.operands[-1].append(value_273)
        state.global_vendor_loader_src_config_entry_ts_Entry__e5ad9c4023.value = value_273
        value_274 = unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_mo_76b1662fa2(state)
        _roots.operands[-1].append(value_274)
        state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b.value = value_274
        value_275 = unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts__initi_519189bab5(state)
        state.global_vendor_loader_src_config_entry_ts__initi_11055954db.value = value_275
        value_276 = unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_Real_b614cabaff(state)
        _roots.operands[-1].append(value_276)
        state.global_vendor_loader_src_config_isolate_ts_Real_6cb79bc621.value = value_276
        value_277 = unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_Loca_dcf4a0f9fb(state)
        _roots.operands[-1].append(value_277)
        state.global_vendor_loader_src_config_isolate_ts_Loca_8b43938347.value = value_277
        value_278 = unit_85a185a4b744.fn_vendor_loader_src_config_isolate_ts_Glob_f575ab0425(state)
        _roots.operands[-1].append(value_278)
        state.global_vendor_loader_src_config_isolate_ts_Glob_449e5b0809.value = value_278
        value_279 = unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts_t2p__b52e472e38(state)
        _roots.operands[-1].append(value_279)
        state.global_vendor_loader_src_config_isolate_ts_t2p__31e2430248.value = value_279
        value_280 = unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts__ini_3c8b376590(state)
        state.global_vendor_loader_src_config_isolate_ts__ini_35ecf5a03f.value = value_280
        value_281 = unit_67d294ad5d03.fn_vendor_loader_src_index_ts_Loader_2737___984aa92f3f(state)
        _roots.operands[-1].append(value_281)
        state.global_vendor_loader_src_index_ts_Loader_2737___21c8043d1d.value = value_281
        value_282 = unit_67d294ad5d03.fn_vendor_loader_src_index_ts_t2p_default_e_3179eeda8b(state)
        _roots.operands[-1].append(value_282)
        state.global_vendor_loader_src_index_ts_t2p_default_e_dda9349721.value = value_282
        value_283 = unit_67d294ad5d03.fn_vendor_loader_src_index_ts_t2p_module_re_e98f77011f(state)
        _roots.operands[-1].append(value_283)
        state.global_vendor_loader_src_index_ts_t2p_module_re_416afaca93.value = value_283
        value_284 = unit_67d294ad5d03.fn_vendor_loader_src_index_ts__initializati_b1b1764ea5(state)
        state.global_vendor_loader_src_index_ts__initializati_0419f0c3b2.value = value_284
        value_285 = unit_680ca2b4839a.fn_packages_client_web_src_loader_status_ts_6d405880c8(state)
        _roots.operands[-1].append(value_285)
        state.global_packages_client_web_src_loader_status_ts_8b7c37488d.value = value_285
        value_286 = unit_680ca2b4839a.fn_packages_client_web_src_loader_status_ts_f481834ed6(state)
        _roots.operands[-1].append(value_286)
        state.global_packages_client_web_src_loader_status_ts_99a20eb127.value = value_286
        value_287 = unit_680ca2b4839a.fn_packages_client_web_src_loader_status_ts_ab3b57e492(state)
        _roots.operands[-1].append(value_287)
        state.global_packages_client_web_src_loader_status_ts_e4659bac62.value = value_287
        value_288 = unit_680ca2b4839a.fn_packages_client_web_src_loader_status_ts_ddbc3db81c(state)
        state.global_packages_client_web_src_loader_status_ts_884a72b4fd.value = value_288
        value_289 = unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_r_8286db7981(state)
        _roots.operands[-1].append(value_289)
        state.global_packages_client_web_src_boot_client_ts_r_e278dab6be.value = value_289
        value_290 = unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_196c695b9d(state)
        _roots.operands[-1].append(value_290)
        state.global_packages_client_web_src_boot_client_ts_t_32a2918cad.value = value_290
        value_291 = unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts___c28d82013e(state)
        state.global_packages_client_web_src_boot_client_ts___6b4057fc04.value = value_291
        value_292 = unit_708857095e78.fn_t2p_css_a8d21e421cdf31f04e8e462c59054d88_02ef4377dd(state)
        _roots.operands[-1].append(value_292)
        state.global_t2p_css_a8d21e421cdf31f04e8e462c59054d88_5ceff54837.value = value_292
        value_293 = unit_570d2b67ab79.fn_packages_client_web_src_boot_page_ts_Boo_d239d7018c(state)
        _roots.operands[-1].append(value_293)
        state.global_packages_client_web_src_boot_page_ts_Boo_4c57020885.value = value_293
        value_294 = unit_570d2b67ab79.fn_packages_client_web_src_boot_page_ts_t2p_a4ef7a95e5(state)
        _roots.operands[-1].append(value_294)
        state.global_packages_client_web_src_boot_page_ts_t2p_d51c61a568.value = value_294
        value_295 = unit_570d2b67ab79.fn_packages_client_web_src_boot_page_ts__in_8a86e6f1e3(state)
        state.global_packages_client_web_src_boot_page_ts__in_8de3244aeb.value = value_295
        value_296 = unit_9c5df2260528.fn_packages_client_web_src_mount_ts_t2p_mod_3978921e51(state)
        _roots.operands[-1].append(value_296)
        state.global_packages_client_web_src_mount_ts_t2p_mod_f5d82ddd96.value = value_296
        value_297 = unit_9c5df2260528.fn_packages_client_web_src_mount_ts__initia_b464b48d8f(state)
        state.global_packages_client_web_src_mount_ts__initia_330ab3fe0b.value = value_297
        value_298 = unit_8503b917afb1.fn_packages_client_store_lib_index_js____ds_a22ebc8c73(state)
        _roots.operands[-1].append(value_298)
        state.global_packages_client_store_lib_index_js____ds_7889e99493.value = value_298
        value_299 = unit_36328be6458a.fn_packages_client_store_lib_index_js_t2p_m_d836d6bb4f(state)
        _roots.operands[-1].append(value_299)
        state.global_packages_client_store_lib_index_js_t2p_m_7d094b72ab.value = value_299
        value_300 = unit_8503b917afb1.fn_packages_client_store_lib_index_js__init_71dfac5a51(state)
        state.global_packages_client_store_lib_index_js__init_eb5f62b782.value = value_300
        value_301 = unit_f0d83459cae0.fn_packages_client_web_src_platform_ts_PLAT_e52f8948de(state)
        _roots.operands[-1].append(value_301)
        state.global_packages_client_web_src_platform_ts_PLAT_ce1c69a325.value = value_301
        value_302 = unit_f0d83459cae0.fn_packages_client_web_src_platform_ts_STAT_4fe2f41f37(state)
        _roots.operands[-1].append(value_302)
        state.global_packages_client_web_src_platform_ts_STAT_b6aac517fb.value = value_302
        value_303 = unit_f0d83459cae0.fn_packages_client_web_src_platform_ts_PREL_6979f522af(state)
        _roots.operands[-1].append(value_303)
        state.global_packages_client_web_src_platform_ts_PREL_f9b5fb20de.value = value_303
        value_304 = unit_f0d83459cae0.fn_packages_client_web_src_platform_ts_t2p__48ad138162(state)
        _roots.operands[-1].append(value_304)
        state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7.value = value_304
        value_305 = unit_f0d83459cae0.fn_packages_client_web_src_platform_ts__ini_f39e570753(state)
        state.global_packages_client_web_src_platform_ts__ini_8fd3d0cdad.value = value_305
        value_306 = unit_7f5e3bef4316.fn_packages_client_web_src_seed_ts_t2p_modu_34161729f6(state)
        _roots.operands[-1].append(value_306)
        state.global_packages_client_web_src_seed_ts_t2p_modu_cfb692a36b.value = value_306
        value_307 = unit_7f5e3bef4316.fn_packages_client_web_src_seed_ts__initial_0990e5225c(state)
        state.global_packages_client_web_src_seed_ts__initial_4f04730439.value = value_307
        value_308 = unit_5f09182f196e.fn_packages_client_web_src_window_drag_regi_8673e64fd1(state)
        _roots.operands[-1].append(value_308)
        state.global_packages_client_web_src_window_drag_regi_ec9b50165a.value = value_308
        value_309 = unit_5f09182f196e.fn_packages_client_web_src_window_drag_regi_3923a20b90(state)
        _roots.operands[-1].append(value_309)
        state.global_packages_client_web_src_window_drag_regi_2954ff1ddc.value = value_309
        value_310 = unit_5f09182f196e.fn_packages_client_web_src_window_drag_regi_ece40384d1(state)
        _roots.operands[-1].append(value_310)
        state.global_packages_client_web_src_window_drag_regi_98c8ef3e4d.value = value_310
        value_311 = unit_5f09182f196e.fn_packages_client_web_src_window_drag_regi_1dc30e9e02(state)
        _roots.operands[-1].append(value_311)
        state.global_packages_client_web_src_window_drag_regi_bba796d2d1.value = value_311
        value_312 = unit_5f09182f196e.fn_packages_client_web_src_window_drag_regi_8bdf8fe051(state)
        state.global_packages_client_web_src_window_drag_regi_63e4c2e990.value = value_312
        value_313 = unit_f7c13dabac4e.fn_packages_client_web_src_window_drag_reca_ba80430658(state)
        _roots.operands[-1].append(value_313)
        state.global_packages_client_web_src_window_drag_reca_5218dbbd3f.value = value_313
        value_314 = unit_f7c13dabac4e.fn_packages_client_web_src_window_drag_reca_ac11bb4c9b(state)
        _roots.operands[-1].append(value_314)
        state.global_packages_client_web_src_window_drag_reca_65846aa729.value = value_314
        value_315 = unit_f7c13dabac4e.fn_packages_client_web_src_window_drag_reca_29e7db1a82(state)
        _roots.operands[-1].append(value_315)
        state.global_packages_client_web_src_window_drag_reca_49b7c10b36.value = value_315
        value_316 = unit_f7c13dabac4e.fn_packages_client_web_src_window_drag_reca_c722077cb4(state)
        _roots.operands[-1].append(value_316)
        state.global_packages_client_web_src_window_drag_reca_e7ab97e7f0.value = value_316
        value_317 = unit_f7c13dabac4e.fn_packages_client_web_src_window_drag_reca_672a85a65b(state)
        state.global_packages_client_web_src_window_drag_reca_422f0d600d.value = value_317
        value_318 = unit_6c074d8669d7.fn_t2p_css_a545fecbb1190187e7f1312ed7fa60bb_382b1cd256(state)
        _roots.operands[-1].append(value_318)
        state.global_t2p_css_a545fecbb1190187e7f1312ed7fa60bb_e81ca4d834.value = value_318
        value_319 = unit_b90ca878708d.fn_packages_client_web_src_boot_ts_AppWebEn_34f25979d5(state)
        _roots.operands[-1].append(value_319)
        state.global_packages_client_web_src_boot_ts_AppWebEn_b559bfdf3b.value = value_319
        value_320 = unit_6dba4ea30aa8.fn_packages_client_web_src_boot_ts_t2p_modu_82e62f3b9e(state)
        _roots.operands[-1].append(value_320)
        state.global_packages_client_web_src_boot_ts_t2p_modu_3733135614.value = value_320
        value_321 = unit_ff604e797b52.fn_packages_client_web_src_boot_ts__initial_4e60e9c8ce(state)
        state.global_packages_client_web_src_boot_ts__initial_71e0044d39.value = value_321
        value_322 = unit_878443450893.fn_packages_client_web_src_apply_injections_13e324102c(state)
        _roots.operands[-1].append(value_322)
        state.global_packages_client_web_src_apply_injections_0e4f76a84a.value = value_322
        value_323 = unit_878443450893.fn_packages_client_web_src_apply_injections_f37db41602(state)
        state.global_packages_client_web_src_apply_injections_f04fb3d8d5.value = value_323
        value_324 = unit_6848f9fdaa5d.fn_packages_client_web_src_index_ts_t2p_mod_64218b1c29(state)
        _roots.operands[-1].append(value_324)
        state.global_packages_client_web_src_index_ts_t2p_mod_89edb2e9f0.value = value_324
        value_325 = unit_6848f9fdaa5d.fn_packages_client_web_src_index_ts__initia_045fd7f69a(state)
        state.global_packages_client_web_src_index_ts__initia_06c4ef9e7e.value = value_325
        value_326 = unit_91049fe1db08.fn_boot_0_script_mjs_t2p_module_record___in_bce0da1a11(state)
        _roots.operands[-1].append(value_326)
        state.global_boot_0_script_mjs_t2p_module_record____49802d15f5.value = value_326
        value_327 = unit_91049fe1db08.fn_boot_0_script_mjs__initialization_cell___c6afc2f872(state)
        state.global_boot_0_script_mjs__initialization_cell___052f118bec.value = value_327
        value_328 = unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_module_record__966aa2f54d(state)
        _roots.operands[-1].append(value_328)
        state.global_boot_1_script_src_mjs_t2p_module_record__9ead9488b2.value = value_328
        value_329 = unit_2a1fc5025fbf.fn_boot_1_script_src_mjs__initialization_ce_09d11f64bc(state)
        state.global_boot_1_script_src_mjs__initialization_ce_078696c4fd.value = value_329
        value_330 = unit_fb9171952b47.fn_boot_2_global_mjs_t2p_module_record___in_f8dc4dc2c5(state)
        _roots.operands[-1].append(value_330)
        state.global_boot_2_global_mjs_t2p_module_record____c63ab7a6f5.value = value_330
        value_331 = unit_fb9171952b47.fn_boot_2_global_mjs__initialization_cell___e307542d8d(state)
        state.global_boot_2_global_mjs__initialization_cell___9e236bb6c6.value = value_331
        value_332 = unit_0657afd1c2b2.fn_boot_3_theme_mjs_t2p_module_record___ini_f3815fbc67(state)
        _roots.operands[-1].append(value_332)
        state.global_boot_3_theme_mjs_t2p_module_record____b70b57dd38.value = value_332
        value_333 = unit_0657afd1c2b2.fn_boot_3_theme_mjs__initialization_cell____2641d1e730(state)
        state.global_boot_3_theme_mjs__initialization_cell____f42a73d236.value = value_333
        value_334 = unit_a33bea6812e1.fn_boot_4_ready_mjs_t2p_module_record___ini_f8018deffb(state)
        _roots.operands[-1].append(value_334)
        state.global_boot_4_ready_mjs_t2p_module_record____d43407b8c1.value = value_334
        value_335 = unit_a33bea6812e1.fn_boot_4_ready_mjs__initialization_cell____a1672a5765(state)
        state.global_boot_4_ready_mjs__initialization_cell____9af91aae0f.value = value_335
        value_336 = unit_fd53ac921e78.fn_resource_0_mjs_t2p_module_record___initi_7999263dc3(state)
        _roots.operands[-1].append(value_336)
        state.global_resource_0_mjs_t2p_module_record____0362386b04.value = value_336
        value_337 = unit_92acebb02250.fn_resource_0_mjs__initialization_cell____i_7809260fd4(state)
        state.global_resource_0_mjs__initialization_cell_____efa7661cbf.value = value_337
        value_338 = unit_17b1a78e7b29.fn_chunk_react_dom_client_mjs_t2p_module_re_fdabcdd8f2(state)
        _roots.operands[-1].append(value_338)
        state.global_chunk_react_dom_client_mjs_t2p_module_re_9500d5cf32.value = value_338
        value_339 = unit_b4b7c03c12ae.fn_chunk_react_dom_client_mjs__initializati_11743747aa(state)
        state.global_chunk_react_dom_client_mjs__initializati_3a398e7f24.value = value_339
        value_340 = unit_a3318a38934e.fn_chunk_react_dom_mjs_t2p_module_record____a658f7fe8b(state)
        _roots.operands[-1].append(value_340)
        state.global_chunk_react_dom_mjs_t2p_module_record____3258dc0eec.value = value_340
        value_341 = unit_a3318a38934e.fn_chunk_react_dom_mjs__initialization_cell_6263e18c6e(state)
        state.global_chunk_react_dom_mjs__initialization_cell_f59f9dcb4f.value = value_341
        value_342 = unit_9d44f8c88401.fn_chunk_react_jsx_runtime_mjs_t2p_module_r_14a5c346dc(state)
        _roots.operands[-1].append(value_342)
        state.global_chunk_react_jsx_runtime_mjs_t2p_module_r_fc30033395.value = value_342
        value_343 = unit_9d44f8c88401.fn_chunk_react_jsx_runtime_mjs__initializat_173d77a9bb(state)
        state.global_chunk_react_jsx_runtime_mjs__initializat_f1d613dcef.value = value_343
        value_344 = unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_module_recor_b1a087ff11(state)
        _roots.operands[-1].append(value_344)
        state.global_chunk_react_virtual_mjs_t2p_module_recor_3eebd3e669.value = value_344
        value_345 = unit_9e9201baafa1.fn_chunk_react_virtual_mjs__initialization__35857d03c9(state)
        state.global_chunk_react_virtual_mjs__initialization__ff965caf2f.value = value_345
        value_346 = unit_18aded78191e.fn_chunk_react_mjs_t2p_module_record___init_fbfdaa54f1(state)
        _roots.operands[-1].append(value_346)
        state.global_chunk_react_mjs_t2p_module_record____d611a4b3b8.value = value_346
        value_347 = unit_f7fbc2355203.fn_chunk_react_mjs__initialization_cell_____036509b180(state)
        state.global_chunk_react_mjs__initialization_cell_____64220df76c.value = value_347
        value_348 = unit_8dcae54a4582.fn_chunk_rolldown_runtime_mjs_t2p_module_re_4cf616b555(state)
        _roots.operands[-1].append(value_348)
        state.global_chunk_rolldown_runtime_mjs_t2p_module_re_6a8e582557.value = value_348
        value_349 = unit_8dcae54a4582.fn_chunk_rolldown_runtime_mjs__initializati_3576dc8a39(state)
        state.global_chunk_rolldown_runtime_mjs__initializati_208e4594d6.value = value_349
        value_350 = unit_b70bec4e12f7.fn_apps_web_src_main_ts_desktop_389___initi_045c2640be(state)
        _roots.operands[-1].append(value_350)
        state.global_apps_web_src_main_ts_desktop_389____5f6ca0c983.value = value_350
        value_351 = unit_b70bec4e12f7.fn_apps_web_src_main_ts_reportFailure_454___88ce4ec52b(state)
        _roots.operands[-1].append(value_351)
        state.global_apps_web_src_main_ts_reportFailure_454___1c95c2187f.value = value_351
        value_352 = unit_b70bec4e12f7.fn_apps_web_src_main_ts_t2p_module_record___94f8d4fe4a(state)
        _roots.operands[-1].append(value_352)
        state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7.value = value_352
        value_353 = unit_b70bec4e12f7.fn_apps_web_src_main_ts__initialization_cel_8f56683f8b(state)
        state.global_apps_web_src_main_ts__initialization_cel_f4cf18fbb3.value = value_353
        value_354 = unit_2937b0e65c54.fn_browser_replay_driver__startup__initiali_395ddb9abb(state)
        state.global_browser_replay_driver__startup__initiali_d7bb474231.value = value_354

def _initialize(state):
    with state._lock:
        state._require_open()
        if "harness._translated" in state._packages: return
        if "harness._translated" in state._package_errors: raise state._package_errors["harness._translated"]
        initialize_pcc_electron(state)
        initialize_pcc_js(state)
        initialize_pcc_node_runtime(state)
        initialize_pcc_npm_immer(state)
        initialize_pcc_npm_zod(state)
        initialize_pcc_npm_zustand(state)
        initialize_pcc_web(state)
        try:
            _initialize_globals(state)
        except BaseException as error:
            state._package_errors["harness._translated"] = error
            raise
        state._packages.add("harness._translated")

class Program:
    def __init__(self, context=None, *, entry_mode=None):
        self.context = _Context(False if entry_mode is None else entry_mode) if context is None else context
        if not isinstance(self.context, _Context): raise TypeError('incompatible execution context')
        if entry_mode is not None and self.context._entry_mode != entry_mode: raise ValueError('context entry role differs')
        with self.context._lock:
            _initialize(self.context)

    def close(self):
        self.context.close()

    def __enter__(self):
        self.context._require_open()
        return self

    def __exit__(self, *ignored):
        self.close()

    def call(self, name, *args):
        state = self.context
        with state._lock:
            state._require_open()
            if name == "@entry":
                if len(args) != 0: raise TypeError('direct function argument count')
                try:
                    value = unit_b1b1f59cbf3f.fn_browser_replay_driver_t2p_session_main___d20d864f0a(state)
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            raise KeyError(name)

    def run(self):
        return self.call('@entry')
