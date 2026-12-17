class QueuePreviewer:
    @classmethod
    def INPUT_TYPES(s):
        # Absolutely empty inputs
        return {"required": {}}

    # No outputs either! We're JS hacking this one all the way, babey!
    RETURN_TYPES = ()
    FUNCTION = "do_nothing"
    CATEGORY = "Fams/Viewers"
    
    # OUTPUT_NODE = True tells ComfyUI not to prune this node 
    # even though it doesn't connect to anything.
    OUTPUT_NODE = True 

    def do_nothing(self):
        # This function will never actually be called, 
        # but ComfyUI requires it to exist.
        return ()

class FamDebugger:
    @classmethod
    def INPUT_TYPES(s):
        return {"required": {}, "optional": {"latent": ("LATENT",)}}

    RETURN_TYPES = ("LATENT",)
    FUNCTION = "print_debug_info"
    OUTPUT_NODE = True
    CATEGORY = "Fams/Debug"

    def print_debug_info(self, latent=None):
        if latent is None:
            print("[Debugger] no latent connected")
            return (None,)
        s = latent["samples"]
        print(f"[🐛] latent shape={tuple(s.shape)} dtype={s.dtype} "
              f"mean={s.mean().item():.4f} std={s.std().item():.4f}")
        print(f"[🐛] nan={torch.isnan(s).sum().item()} inf={torch.isinf(s).sum().item()}")
        return (latent,)