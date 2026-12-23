package com.vanigaranaya.loanservice.exception;

import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.ResponseStatus;

@ResponseStatus(HttpStatus.BAD_REQUEST)
public class NotValidValueException extends RuntimeException {
    public NotValidValueException(String message) {
        super(message);
    }
}
