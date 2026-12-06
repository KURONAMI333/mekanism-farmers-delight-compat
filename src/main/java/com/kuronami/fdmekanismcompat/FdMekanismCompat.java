package com.kuronami.fdmekanismcompat;

import com.mojang.logging.LogUtils;

import net.neoforged.bus.api.IEventBus;
import net.neoforged.fml.ModContainer;
import net.neoforged.fml.common.Mod;

import org.slf4j.Logger;

/**
 * Farmer's Delight &amp; Mekanism Compat
 *
 * Data-only addon: every {@code mekanism:crushing} biofuel recipe lives under
 * {@code data/fd_mekanism_compat/recipe/crushing/biofuel/}. Each recipe turns
 * one Farmer's Delight crop or ingredient into {@code mekanism:bio_fuel} (or
 * {@code mekanism:block_bio_fuel} for crates and bales) in Mekanism's Crusher.
 *
 * There is no runtime code to register: Mekanism loads the crushing recipes
 * from the datapack.
 */
@Mod(FdMekanismCompat.MODID)
public final class FdMekanismCompat {

    public static final String MODID = "fd_mekanism_compat";
    public static final Logger LOGGER = LogUtils.getLogger();

    public FdMekanismCompat(IEventBus modEventBus, ModContainer modContainer) {
        LOGGER.info("Farmer's Delight & Mekanism Compat loaded: crushing biofuel recipes are data-driven");
    }
}
