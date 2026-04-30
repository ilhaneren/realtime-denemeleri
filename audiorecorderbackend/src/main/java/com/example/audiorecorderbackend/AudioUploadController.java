package com.example.audiorecorderbackend;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

@RestController
public class AudioUploadController {

    private static final Logger logger = LoggerFactory.getLogger(AudioUploadController.class);

    @PostMapping("/uploadAudio")
    public ResponseEntity<String> uploadAudio(@RequestParam("audio") MultipartFile audioFile) {
        try {
            logger.info("Alınan dosya adı: {}", audioFile.getOriginalFilename());
            // İsteğe bağlı: Dosyayı sunucuda bir klasöre kaydedebilirsiniz
            // Path path = Paths.get("uploads/" + audioFile.getOriginalFilename());
            // Files.write(path, audioFile.getBytes());

            return ResponseEntity.ok("Dosya başarıyla yüklendi");
        } catch (Exception e) {
            logger.error("Dosya yükleme sırasında hata oluştu", e);
            return ResponseEntity.status(500).body("Dosya yükleme sırasında hata oluştu");
        }
    }
}
